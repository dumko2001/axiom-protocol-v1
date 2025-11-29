# The Axiom Protocol (V1)
> **Layer 3 Infrastructure for Machine Trust & Programmable Liability.**

The Axiom Protocol is a decentralized infrastructure that binds **AI Agents** to **Financial Liability** and **Cryptographic Identity**. It enables a new economy where autonomous agents can be trusted to execute high-value tasks because they have "Skin in the Game."

## 🏗 System Architecture

```mermaid
graph TD
    User((User)) -->|Hires| Portal[Axiom Portal (Web/App)]
    Portal -->|Orchestrates| Agent[AI Agent (Python SDK)]
    
    subgraph "Layer 3: Machine Trust"
        Agent -->|Signs Action| TEE[Hardware Enclave (Android)]
        Agent -->|Stakes Funds| Vault[InsuranceVault.sol]
        Agent -->|Proves Identity| ID[IdentityRegistry.sol]
    end
    
    subgraph "Layer 1/2: Settlement"
        Vault -->|Polygon Amoy| Blockchain[(Polygon Blockchain)]
        ID -->|Anon Aadhaar| ZK[ZK Proof Verifier]
    end
```

## 🧩 Components

### 1. Smart Contracts (`/contracts`)
- **`InsuranceVault.sol`**: Holds the agent's stake. If the agent misbehaves, funds are slashed.
- **`RealIdentityRegistry.sol`**: Links an Agent's Wallet to a Human Identity using **Anon Aadhaar** (ZK Proofs), ensuring Sybil resistance without doxxing.

### 2. The Axiom SDK (`/sdk`)
- **`axiom` Python Package**: A standardized interface for Agents to:
    - Manage Wallets (ERC-4337).
    - Generate "Reasoning Traces" (Logs of *why* they did something).
    - Interact with the Insurance Vault.

### 3. Reference Agents (`/examples`)
- **`tatkal_bot.py`**: A time-critical agent that books IRCTC tickets. It proves "Speed as a Service."
- **`cricket_bot.py`**: A data oracle that bets on match outcomes. It proves "Truth as a Service."

### 4. Hardware Root of Trust (`/android`)
- **`AxiomSigner.kt`**: Native Android code that uses the **Secure Enclave (TEE)** to generate keys that cannot be extracted. This binds the Agent to a physical device.

### 5. Consumer Interfaces (`/apps`)
- **`axiom-web`**: A React + Vite Web App for users to Manage Identity, Hire Agents, and Verify Provenance.
- **`axiom_portal.py`**: A Python-based CLI simulation of the "Super App."

## 🚀 Quick Start

### Prerequisites
- Node.js & NPM
- Python 3.10+
- Hardhat

### 1. Install Dependencies
```bash
# Install Contract Dependencies
npm install

# Install Python SDK Dependencies
pip install -r requirements.txt
```

### 2. Deploy Contracts (Amoy Testnet)
Create a `.env` file with `PRIVATE_KEY` and `POLYGONSCAN_API_KEY`.
```bash
npx hardhat run scripts/deploy.ts --network amoy
```

### 3. Run the Web Interface
```bash
cd apps/axiom-web
npm install
npm run dev
```

## 🛡 Security Model
1.  **Identity**: Verified via Government ID (Aadhaar) using Zero-Knowledge Proofs.
2.  **Liability**: Guaranteed via on-chain staking (`InsuranceVault`).
3.  **Provenance**: Guaranteed via Hardware Signing (Android TEE).

## 📜 License
MIT
