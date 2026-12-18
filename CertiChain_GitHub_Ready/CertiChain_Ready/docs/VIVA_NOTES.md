# Viva notes

- Solidity: programming language used to write smart contracts for Ethereum-compatible blockchains.
- Ganache: local Ethereum-compatible blockchain used for development and testing.
- Web3.py: Python library used to communicate with blockchain nodes and smart contracts.
- SQLite: lightweight relational database used to store student and certificate metadata.
- SHA-256: cryptographic hash function that produces a 256-bit digest, commonly shown as 64 hexadecimal characters.
- Smart contract: program deployed on blockchain and executed by transactions or read-only calls.
- Transaction: state-changing blockchain operation; it consumes gas.
- Call: read-only contract operation; it does not create a transaction.
- Off-chain: the actual PDF is stored in local file storage.
- On-chain: certificate ID, hash, validity and issue timestamp are stored in the contract.
- QR: in this project it contains the certificate ID used by the ID verification endpoint.
- Limitation: a hash match proves file integrity against the stored hash, not the truth of the original academic claim.
