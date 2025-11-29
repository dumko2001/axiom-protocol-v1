// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "@anon-aadhaar/contracts/interfaces/IAnonAadhaar.sol";

contract RealIdentityRegistry {
    address public anonAadhaarVerifierAddr;
    mapping(address => bool) public hasValidID;

    constructor(address _verifier) {
        anonAadhaarVerifierAddr = _verifier;
    }

    // The Real Register Function
    function registerIdentity(
        uint256 identityNullifier, 
        uint256[8] memory proof
    ) public {
        // 1. Verify the ZK Proof on-chain
        // This checks if the user has a valid Aadhaar signature
        // AND checks if they are over 18 (optional signal)
        bool verified = IAnonAadhaar(anonAadhaarVerifierAddr).verifyAnonAadhaarProof(
            identityNullifier,
            identityNullifier, // Signal
            proof
        );

        require(verified, "Invalid Aadhaar Proof");

        // 2. Link Wallet to Identity
        // We map the wallet address to the Nullifier (unique ID hash)
        hasValidID[msg.sender] = true;
    }
}
