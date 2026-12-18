import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

def setting(name: str, default: str) -> str:
    return os.getenv(name, default)

APP_NAME = setting("APP_NAME", "CertiChain")
GANACHE_RPC_URL = setting("GANACHE_RPC_URL", "http://127.0.0.1:8545")
CHAIN_ID = int(setting("CHAIN_ID", "1337"))
ADMIN_ADDRESS = setting("ADMIN_ADDRESS", "")
CONTRACT_ADDRESS = setting("CONTRACT_ADDRESS", "")
CONTRACT_ABI_PATH = ROOT / setting("CONTRACT_ABI_PATH", "backend/contract_abi.json")
DATABASE_PATH = ROOT / setting("DATABASE_PATH", "database/certichain.db")
UPLOAD_DIR = ROOT / setting("UPLOAD_DIR", "storage/certificates")
QR_DIR = ROOT / setting("QR_DIR", "storage/qr")
MAX_UPLOAD_MB = int(setting("MAX_UPLOAD_MB", "10"))
FRONTEND_DIR = ROOT / "frontend"
