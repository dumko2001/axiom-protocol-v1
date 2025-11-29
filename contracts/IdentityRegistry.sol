// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "@openzeppelin/contracts/access/Ownable.sol";

contract IdentityRegistry is Ownable {
    mapping(address => bool) public isVerified;
    mapping(address => bytes32) public identityHashes;

    event IdentityVerified(address indexed account, bytes32 identityHash);
    event IdentityRevoked(address indexed account);

    constructor() Ownable(msg.sender) {}

    modifier onlyVerified(address account) {
        require(isVerified[account], "Account not verified");
        _;
    }

    function register(address account, bytes32 identityHash) external onlyOwner {
        // In a real ZK system, this would verify a proof.
        // For MVP, the "Oracle" (Owner) pushes the verification status.
        isVerified[account] = true;
        identityHashes[account] = identityHash;
        emit IdentityVerified(account, identityHash);
    }

    function revoke(address account) external onlyOwner {
        isVerified[account] = false;
        delete identityHashes[account];
        emit IdentityRevoked(account);
    }

    function verify(address account) external view returns (bool) {
        return isVerified[account];
    }
}
