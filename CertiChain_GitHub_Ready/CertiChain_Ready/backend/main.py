import uuid
from pathlib import Path
from datetime import date
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from backend.config import APP_NAME, UPLOAD_DIR, MAX_UPLOAD_MB, FRONTEND_DIR
from backend.database import init_db, get_connection
from backend.hashing import sha256_file
from backend.blockchain import issue_on_chain, verify_on_chain, get_on_chain, revoke_on_chain, get_web3
from backend.qr import create_qr

app = FastAPI(title=APP_NAME, version="1.0.0")

@app.on_event("startup")
def startup():
    init_db()
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

@app.get("/")
def home():
    return FileResponse(FRONTEND_DIR / "index.html")

@app.get("/api/health")
def health():
    try:
        w3 = get_web3()
        return {"status": "ok", "blockchain": "connected", "chain_id": w3.eth.chain_id}
    except Exception as exc:
        return {"status": "degraded", "blockchain": "disconnected", "detail": str(exc)}

@app.get("/api/stats")
def stats():
    with get_connection() as conn:
        total = conn.execute("SELECT COUNT(*) FROM certificates").fetchone()[0]
        valid = conn.execute("SELECT COUNT(*) FROM certificates WHERE status='Valid'").fetchone()[0]
        revoked = conn.execute("SELECT COUNT(*) FROM certificates WHERE status='Revoked'").fetchone()[0]
    return {"total": total, "valid": valid, "revoked": revoked}

@app.get("/api/certificates")
def list_certificates():
    with get_connection() as conn:
        rows = conn.execute("SELECT certificate_id,student_name,course_name,institution,issue_date,status,transaction_hash,created_at FROM certificates ORDER BY id DESC").fetchall()
    return [dict(row) for row in rows]

@app.post("/api/issue")
async def issue_certificate(student_name: str = Form(...), course_name: str = Form(...), institution: str = Form(...), issue_date: str = Form(...), file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Please upload a PDF certificate.")
    content = await file.read()
    if len(content) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(413, f"File exceeds {MAX_UPLOAD_MB} MB.")
    cert_id = "CERT-" + uuid.uuid4().hex[:10].upper()
    safe_name = Path(file.filename).name
    saved = UPLOAD_DIR / f"{cert_id}.pdf"
    saved.write_bytes(content)
    file_hash = sha256_file(str(saved))
    try:
        tx_hash = issue_on_chain(cert_id, file_hash)
        create_qr(cert_id)
    except Exception as exc:
        saved.unlink(missing_ok=True)
        raise HTTPException(503, str(exc))
    with get_connection() as conn:
        conn.execute("INSERT INTO certificates (certificate_id,student_name,course_name,institution,file_name,file_path,file_hash,issue_date,status,transaction_hash) VALUES (?,?,?,?,?,?,?,?,?,?)",
                     (cert_id, student_name, course_name, institution, safe_name, str(saved), file_hash, issue_date or str(date.today()), "Valid", tx_hash))
    return {"success": True, "certificate_id": cert_id, "file_hash": file_hash, "transaction_hash": tx_hash, "qr_url": f"/api/qr/{cert_id}", "message": "Certificate issued and recorded on blockchain."}

@app.post("/api/verify")
async def verify_upload(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "Please upload a PDF certificate.")
    content = await file.read()
    if len(content) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(413, f"File exceeds {MAX_UPLOAD_MB} MB.")
    temp = UPLOAD_DIR / f"verify-{uuid.uuid4().hex}.pdf"
    temp.write_bytes(content)
    try:
        digest = sha256_file(str(temp))
        with get_connection() as conn:
            rows = conn.execute("SELECT certificate_id,student_name,course_name,institution,status FROM certificates WHERE file_hash=?", (digest,)).fetchall()
        for row in rows:
            chain = get_on_chain(row["certificate_id"])
            valid = verify_on_chain(row["certificate_id"], digest) and chain["valid"] and row["status"] == "Valid"
            if valid:
                return {"verified": True, "certificate_id": row["certificate_id"], "student_name": row["student_name"], "course_name": row["course_name"], "institution": row["institution"], "status": "Valid", "message": "Certificate hash matches blockchain."}
        return {"verified": False, "message": "No matching valid certificate found. File may be altered or unissued."}
    except Exception as exc:
        raise HTTPException(503, str(exc))
    finally:
        temp.unlink(missing_ok=True)

@app.get("/api/verify/{certificate_id}")
def verify_by_id(certificate_id: str):
    try:
        chain = get_on_chain(certificate_id)
    except Exception as exc:
        raise HTTPException(503, str(exc))
    if not chain["certificate_id"]:
        return {"verified": False, "message": "Certificate ID not found on blockchain."}
    with get_connection() as conn:
        row = conn.execute("SELECT student_name,course_name,institution,status FROM certificates WHERE certificate_id=?", (certificate_id,)).fetchone()
    if not row: return {"verified": False, "message": "Certificate metadata not found in application database."}
    valid = chain["valid"] and row["status"] == "Valid"
    return {"verified": valid, "certificate_id": certificate_id, "student_name": row["student_name"], "course_name": row["course_name"], "institution": row["institution"], "status": row["status"], "message": "Certificate is valid." if valid else "Certificate has been revoked or is invalid."}

@app.post("/api/revoke/{certificate_id}")
def revoke_certificate(certificate_id: str):
    try:
        tx = revoke_on_chain(certificate_id)
        with get_connection() as conn:
            conn.execute("UPDATE certificates SET status='Revoked' WHERE certificate_id=?", (certificate_id,))
        return {"success": True, "transaction_hash": tx, "message": "Certificate revoked."}
    except Exception as exc:
        raise HTTPException(400, str(exc))

@app.get("/api/qr/{certificate_id}")
def qr_image(certificate_id: str):
    path = Path(create_qr(certificate_id))
    return FileResponse(path, media_type="image/png")

@app.get("/api/certificate/{certificate_id}/pdf")
def download_pdf(certificate_id: str):
    with get_connection() as conn:
        row = conn.execute("SELECT file_path FROM certificates WHERE certificate_id=?", (certificate_id,)).fetchone()
    if not row or not Path(row["file_path"]).exists(): raise HTTPException(404, "PDF not found")
    return FileResponse(row["file_path"], media_type="application/pdf")
