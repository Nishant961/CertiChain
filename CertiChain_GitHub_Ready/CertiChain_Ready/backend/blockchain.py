import json
from web3 import Web3
from backend.config import GANACHE_RPC_URL, CHAIN_ID, CONTRACT_ADDRESS, CONTRACT_ABI_PATH, ADMIN_ADDRESS

class BlockchainError(Exception):
    pass

def get_web3():
    w3 = Web3(Web3.HTTPProvider(GANACHE_RPC_URL, request_kwargs={"timeout": 10}))
    if not w3.is_connected():
        raise BlockchainError(f"Cannot connect to Ganache at {GANACHE_RPC_URL}. Start Ganache first.")
    if w3.eth.chain_id != CHAIN_ID:
        raise BlockchainError(f"Wrong chain ID. Expected {CHAIN_ID}, got {w3.eth.chain_id}.")
    return w3

def get_contract():
    if not CONTRACT_ADDRESS or not CONTRACT_ABI_PATH.exists():
        raise BlockchainError("Contract is not deployed. Run scripts/deploy_windows.bat")
    w3 = get_web3()
    abi = json.loads(CONTRACT_ABI_PATH.read_text(encoding="utf-8"))
    contract = w3.eth.contract(address=Web3.to_checksum_address(CONTRACT_ADDRESS), abi=abi)
    return w3, contract

def sender(w3):
    return Web3.to_checksum_address(ADMIN_ADDRESS or w3.eth.accounts[0])

def issue_on_chain(cert_id, file_hash):
    w3, contract = get_contract()
    tx = contract.functions.issueCertificate(cert_id, file_hash).transact({"from": sender(w3)})
    receipt = w3.eth.wait_for_transaction_receipt(tx, timeout=120)
    if receipt.status != 1: raise BlockchainError("Blockchain issue transaction failed")
    return tx.hex()

def verify_on_chain(cert_id, file_hash):
    _, contract = get_contract()
    return bool(contract.functions.verifyCertificate(cert_id, file_hash).call())

def get_on_chain(cert_id):
    _, contract = get_contract()
    r = contract.functions.getCertificate(cert_id).call()
    return {"certificate_id": r[0], "hash": r[1], "valid": bool(r[2]), "issued_at": int(r[3])}

def revoke_on_chain(cert_id):
    w3, contract = get_contract()
    tx = contract.functions.revokeCertificate(cert_id).transact({"from": sender(w3)})
    receipt = w3.eth.wait_for_transaction_receipt(tx, timeout=120)
    if receipt.status != 1: raise BlockchainError("Blockchain revoke transaction failed")
    return tx.hex()
