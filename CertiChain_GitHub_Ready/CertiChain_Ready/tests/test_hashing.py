import hashlib
from backend.hashing import sha256_file

def test_sha256_file(tmp_path):
    path = tmp_path / "sample.pdf"
    data = b"sample certificate bytes"
    path.write_bytes(data)
    assert sha256_file(str(path)) == hashlib.sha256(data).hexdigest()
