# CertiChain – Blockchain-Based Academic Certificate Verification System

CertiChain is a blockchain-based academic certificate verification system designed to make educational certificates secure, transparent, and tamper-proof.

It uses **SHA-256 hashing** to generate a unique digital fingerprint of certificates and **Ethereum blockchain smart contracts** to verify their authenticity.

## 🚀 Features

- Secure certificate issuance
- SHA-256 certificate hash generation
- Blockchain-based verification
- QR code generation for certificates
- Certificate ID verification
- Tampering detection
- Certificate revocation support
- Web-based dashboard
- SQLite database integration

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API |
| Solidity | Smart contracts |
| Ganache | Local blockchain |
| Web3.py | Blockchain interaction |
| SQLite | Database |
| SHA-256 | Certificate hashing |
| HTML, CSS, JavaScript | Frontend |
| QR Code | Quick certificate verification |

## ⚙️ System Workflow

1. Admin uploads an academic certificate.
2. System generates its SHA-256 hash.
3. Certificate hash is recorded on the blockchain.
4. A unique Certificate ID and QR code are generated.
5. Anyone can verify the certificate.
6. The uploaded certificate is hashed again and compared with the blockchain record.
7. Any modification in the certificate can be detected.

## 📁 Project Structure

```text
CertiChain_Ready/
│
├── backend/
│   ├── main.py
│   ├── blockchain.py
│   ├── hashing.py
│   ├── database.py
│   ├── qr.py
│   └── config.py
│
├── contracts/
│   └── CertificateVerification.sol
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── scripts/
│   └── deploy_contract.py
│
├── tests/
│   ├── test_api.py
│   └── test_hashing.py
│
├── docs/
│   ├── ARCHITECTURE.md
│   └── VIVA_NOTES.md
│
├── requirements.txt
├── .env.example
└── README.md
```

## 💻 Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/CertiChain.git
cd CertiChain
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate it:

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment

Create your `.env` file using `.env.example` and configure the required blockchain settings.

### 5. Start Ganache

Run Ganache and configure the RPC URL and blockchain network settings.

### 6. Deploy Smart Contract

```bash
python scripts/deploy_contract.py
```

### 7. Run Application

```bash
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

Open in browser:

```text
http://127.0.0.1:8000
```

## 🧪 Testing

Run the test suite:

```bash
python -m pytest
```

## 🔐 Security

- SHA-256 hashing for document integrity.
- Blockchain records for transparent verification.
- Private configuration and credentials should remain outside GitHub.
- Certificate modifications can be detected through hash comparison.

## 🔮 Future Scope

- Integration with public Ethereum testnets.
- Cloud-based certificate storage.
- University and college integration.
- Role-based authentication.
- Mobile-friendly verification.
- Deployment on a production server.

## 👨‍💻 Developer

**Nishant Kumar**

Computer Science & Engineering (Artificial Intelligence)

GitHub: [Nishant961](https://github.com/Nishant961)

LinkedIn: [Nishant Kumar](https://www.linkedin.com/in/nishant-kumar-74ab2b3b0/)

---

⭐ If you find this project useful, consider giving it a star!

**Note:** The current setup is intended for local development using Ganache. Production deployment requires suitable hosted blockchain infrastructure and persistent storage.
