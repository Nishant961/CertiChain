import qrcode
from backend.config import QR_DIR

def create_qr(certificate_id: str) -> str:
    QR_DIR.mkdir(parents=True, exist_ok=True)
    path = QR_DIR / f"{certificate_id}.png"
    qrcode.make(certificate_id).save(path)
    return str(path)
