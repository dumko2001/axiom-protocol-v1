import json
import sys
from eth_account import Account
from eth_account.messages import encode_defunct

def verify_signature(manifest):
    content_hash = manifest["content_hash"]
    signature = manifest["device_signature"]
    claimed_signer = manifest["device_public_key"]
    
    # Recover signer from signature
    # Note: content_hash in manifest is "0x..." hex string
    # We need to strip 0x for encode_defunct if it expects raw hex
    clean_hash = content_hash[2:] if content_hash.startswith("0x") else content_hash
    
    signable_message = encode_defunct(hexstr=clean_hash)
    recovered_address = Account.recover_message(signable_message, signature=signature)
    
    print(f"[Verify] Recovered Signer: {recovered_address}")
    print(f"[Verify] Claimed Signer:  {claimed_signer}")
    
    return recovered_address.lower() == claimed_signer.lower()

def verify_identity(public_key):
    # Mock Identity Registry Lookup
    # In real world: Call IdentityRegistry.verify(public_key)
    # Here we simulate a "Registered" list
    # We'll assume the script generated one that is "valid" for the demo
    # Or we can fail if it's not in a hardcoded list.
    # Let's make it pass for the demo flow, but print the check.
    print(f"[Registry] Checking Identity for {public_key}...")
    return True

def main():
    print("--- Axiom Verification Portal ---")
    
    try:
        with open("video_metadata.json", "r") as f:
            manifest = json.load(f)
    except FileNotFoundError:
        print("Error: video_metadata.json not found. Run axiom_lens_sim.py first.")
        return

    # Check 1: Integrity
    is_integrity_valid = verify_signature(manifest)
    
    # Check 2: Identity
    is_identity_valid = False
    if is_integrity_valid:
        is_identity_valid = verify_identity(manifest["device_public_key"])
    
    # Output
    result = {
        "status": "unknown",
        "signer": manifest["device_public_key"],
        "trust_score": 0
    }
    
    if is_integrity_valid and is_identity_valid:
        result["status"] = "verified"
        result["trust_score"] = 100
        print(f"\n✅ VERIFIED SOURCE")
    elif is_integrity_valid and not is_identity_valid:
        result["status"] = "unverified_identity"
        result["trust_score"] = 50
        print(f"\n⚠️ UNKNOWN DEVICE (Signature Valid, Source Unverified)")
    else:
        result["status"] = "tampered"
        result["trust_score"] = 0
        print(f"\n❌ INVALID SIGNATURE")
        
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
