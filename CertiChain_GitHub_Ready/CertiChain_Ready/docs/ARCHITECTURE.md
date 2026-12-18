# Architecture

Frontend (HTML/CSS/JS) → FastAPI → SHA-256 + Web3.py → Ganache JSON-RPC → Solidity smart contract. SQLite stores application metadata and local PDF paths. QR encodes the certificate ID.

Issue flow: upload PDF → calculate SHA-256 → call `issueCertificate` transaction → wait for receipt → save metadata in SQLite → create QR.

PDF verification: upload PDF → calculate SHA-256 → find matching metadata in SQLite → call contract verification and check on-chain validity → return result.

ID verification: read contract record by ID → compare on-chain validity with local metadata status.

Revocation: admin account calls `revokeCertificate` → update SQLite status.

The PDF is off-chain. Only its SHA-256 digest, certificate ID, validity and issue timestamp are stored on-chain. A matching hash proves byte-for-byte integrity against the recorded hash; it does not independently prove the issuer entered truthful identity or academic information.
