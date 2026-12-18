# CertiChain — Ready-to-run local demo

Blockchain-Based Academic Certificate Verification System using FastAPI, Solidity, Ganache, Web3.py, SQLite and SHA-256.

## One-time Windows setup

Requirements: Windows 10/11, Python 3.11 recommended, Ganache GUI or Ganache CLI. The Ganache RPC endpoint must be `http://127.0.0.1:8545` and chain ID `1337`.

1. Extract this ZIP and open the `CertiChain_Ready` folder in VS Code.
2. Double-click `scripts/setup_windows.bat`. It creates `.venv`, installs all Python dependencies, creates `.env` from the included defaults, and initializes SQLite.
3. Start Ganache and keep it running. Use a local Ganache workspace with RPC `127.0.0.1:8545`, chain ID `1337`, and unlocked test accounts.
4. Double-click `scripts/deploy_windows.bat`. It installs Solidity compiler 0.8.20 if needed, compiles the contract, deploys it using Ganache's first unlocked account, then automatically writes `ADMIN_ADDRESS`, `CONTRACT_ADDRESS`, and the ABI file. No manual address or ABI copy/paste is needed.
5. Double-click `scripts/run_windows.bat`.
6. Open `http://127.0.0.1:8000`. API docs: `http://127.0.0.1:8000/docs`.

## What is automatic

- `.env` is created from `.env.example` by setup.
- SQLite tables are created at app startup.
- Solidity 0.8.20 compiler is installed by the deploy script if not present (first run needs internet).
- Contract ABI and address are saved automatically after deployment.
- PDF SHA-256 hashing and QR generation are automatic.

## Features

- Issue a certificate with student/course/institution details and PDF upload.
- Generate SHA-256 hash and store the hash + certificate ID + validity on the smart contract.
- Store metadata and local PDF path in SQLite; PDF itself stays off-chain.
- Verify by uploading the exact PDF or entering certificate ID.
- Generate QR containing certificate ID.
- Revoke certificates on-chain (only deploying admin account can issue/revoke).
- Dashboard statistics and records table.

## Important environment notes

The default `.env.example` is preconfigured for Ganache localhost. A generated contract address cannot be hardcoded in advance; deployment generates it and writes it into `.env` automatically. Do not reset/recreate the Ganache chain after deploying: resetting it deletes the deployed contract and its records. If you reset Ganache, run the deploy script again. Do not use real wallet keys or real funds; this is a local development/demo project only. `.env`, database files, and uploaded PDFs are git-ignored.

The first deploy downloads Solidity compiler 0.8.20; internet is needed for that one-time download. If Ganache uses a different RPC port or chain ID, the defaults must be adjusted once in `.env`.

## API endpoints

- `GET /api/health`
- `GET /api/stats`
- `GET /api/certificates`
- `POST /api/issue`
- `POST /api/verify`
- `GET /api/verify/{certificate_id}`
- `POST /api/revoke/{certificate_id}`
- `GET /api/qr/{certificate_id}`
- `GET /api/certificate/{certificate_id}/pdf`

## Project structure

- `backend/` FastAPI, database, hashing, blockchain integration and QR utilities
- `contracts/` Solidity smart contract
- `frontend/` dashboard HTML, CSS and JavaScript
- `scripts/` Windows setup, deploy and run scripts
- `database/` SQLite database created automatically
- `storage/` uploaded PDFs and QR images
- `docs/` architecture and viva notes
- `tests/` basic automated tests
