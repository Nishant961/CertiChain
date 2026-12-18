import json, sys
from pathlib import Path
from web3 import Web3
from solcx import compile_source, install_solc
from dotenv import dotenv_values, set_key
ROOT = Path(__file__).resolve().parents[1]
ENV = ROOT / ".env"

def main():
    env = dotenv_values(ENV)
    rpc = env.get("GANACHE_RPC_URL", "http://127.0.0.1:8545")
    expected_chain = int(env.get("CHAIN_ID", "1337"))
    w3 = Web3(Web3.HTTPProvider(rpc, request_kwargs={"timeout": 10}))
    if not w3.is_connected():
        sys.exit("Ganache is not reachable. Start Ganache at http://127.0.0.1:8545 first.")
    if w3.eth.chain_id != expected_chain:
        sys.exit(f"Wrong chain ID: expected {expected_chain}, got {w3.eth.chain_id}.")
    if not w3.eth.accounts: sys.exit("Ganache has no unlocked accounts.")
    admin = Web3.to_checksum_address(env.get("ADMIN_ADDRESS") or w3.eth.accounts[0])
    print("Installing Solidity 0.8.20 if needed (internet required on first run)...")
    install_solc("0.8.20")
    source = (ROOT / "contracts/CertificateVerification.sol").read_text(encoding="utf-8")
    compiled = compile_source(source, output_values=["abi", "bin"], solc_version="0.8.20")
    _, artifact = next(iter(compiled.items()))
    factory = w3.eth.contract(abi=artifact["abi"], bytecode=artifact["bin"])
    tx = factory.constructor().transact({"from": admin})
    receipt = w3.eth.wait_for_transaction_receipt(tx, timeout=120)
    if receipt.status != 1 or not receipt.contractAddress: sys.exit("Contract deployment failed.")
    address = Web3.to_checksum_address(receipt.contractAddress)
    (ROOT / "backend/contract_abi.json").write_text(json.dumps(artifact["abi"], indent=2), encoding="utf-8")
    set_key(str(ENV), "ADMIN_ADDRESS", admin)
    set_key(str(ENV), "CONTRACT_ADDRESS", address)
    print("\nDEPLOYMENT SUCCESSFUL")
    print("Admin:", admin)
    print("Contract:", address)
    print("Transaction:", tx.hex())
    print(".env and ABI updated automatically.")

if __name__ == "__main__": main()
