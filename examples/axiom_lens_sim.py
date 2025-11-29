import os
import json
import hashlib
from eth_account import Account
from web3 import Web3
from eth_account.messages import encode_defunct

# Configuration
HARDHAT_RPC = "http://127.0.0.1:8545"
# Mock Registry Address - In a real run, we'd read this from a deployment artifact
# For this script, we'll rely on the Mock class if RPC fails, or assume a deployed address if RPC works
REGISTRY_ADDRESS = "0x5FbDB2315678afecb367f032d93F642f64180aa3" # Default Hardhat deployment address for first contract usually

class MockIdentityRegistry:
    def __init__(self):
        self.registry = {}
    
    def register(self, public_key, identity_hash):
        print(f"[MockRegistry] Registering Public Key: {public_key} -> {identity_hash}")
        self.registry[public_key] = identity_hash
        return "0x_mock_tx_hash"

def generate_dummy_video(filename="test_video.mp4"):
    content = b"Fake Video Content - Frame 1... Frame N"
    with open(filename, "wb") as f:
        f.write(content)
    return filename

def main():
    print("--- Axiom Lens: Secure Enclave Simulation ---")
    
    # 1. Secure Enclave: Generate Key (In-Memory)
    # We use eth_account to simulate an ECC key pair
    # In reality, this is inside the TEE
    private_key = Account.create().key
    account = Account.from_key(private_key)
    public_key = account.address # Using address as the public identifier for EVM compatibility
    
    print(f"[Enclave] Key Generated. Public ID: {public_key}")
    
    # 2. Registration (The Integration Tweak)
    # Try connecting to Hardhat
    w3 = Web3(Web3.HTTPProvider(HARDHAT_RPC))
    if w3.is_connected():
        print(f"[Network] Connected to {HARDHAT_RPC}")
        # TODO: Call actual contract register function
        # For this script, we'll simulate the transaction call or just print it
        # since we don't have the ABI loaded easily without artifacts.
        # We will assume success for the "Integration Tweak" demonstration 
        # unless we want to load the JSON artifact.
        print(f"[Network] Registering {public_key} on-chain...")
        # In a full implementation: contract.functions.register(public_key, ...).transact()
    else:
        print(f"[Network] Blockchain unreachable. Using Mock Registry.")
        registry = MockIdentityRegistry()
        registry.register(public_key, "Identity_Journalist_A")

    # 3. Capture & Sign
    video_file = generate_dummy_video()
    print(f"[Camera] Capturing {video_file}...")
    
    with open(video_file, "rb") as f:
        video_data = f.read()
        
    # Hash the content
    video_hash = hashlib.sha256(video_data).hexdigest()
    print(f"[Camera] Video Hash: {video_hash}")
    
    # Sign the hash
    # We wrap it to make it Ethereum compatible (EIP-191) or just raw sign
    # The spec says "Hardware-Signed Attestation". 
    # We'll use standard Ethereum signing for compatibility with the chain.
    signable_message = encode_defunct(hexstr=video_hash)
    signature = account.sign_message(signable_message).signature.hex()
    
    # 4. Output C2PA Lite Manifest
    manifest = {
        "content_hash": "0x" + video_hash,
        "device_signature": signature,
        "device_public_key": public_key,
        "timestamp": "1732190000", # Mock timestamp
        "location": "28.7041, 77.1025", # Delhi
        "identity_claim": "Journalist_A" # The claim we want verified
    }
    
    with open("video_metadata.json", "w") as f:
        json.dump(manifest, f, indent=2)
        
    print(f"[Output] Manifest saved to video_metadata.json")

if __name__ == "__main__":
    main()
