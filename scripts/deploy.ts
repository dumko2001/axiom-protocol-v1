import { ethers } from "hardhat";

async function main() {
    console.log("Starting Deployment to Amoy...");

    // 1. Deploy InsuranceVault
    // Using a Mock USDC Address for Amoy or a placeholder
    const USDC_AMOY = "0x41E94Eb019C0762f9Bfcf9Fb1E58725BfB0e7582";
    const InsuranceVault = await ethers.getContractFactory("InsuranceVault");
    const vault = await InsuranceVault.deploy(USDC_AMOY);
    await vault.waitForDeployment();
    console.log(`InsuranceVault deployed to: ${await vault.getAddress()}`);

    // 2. Deploy RealIdentityRegistry
    // Anon Aadhaar Verifier on Amoy (Placeholder if not known, user to update)
    const ANON_AADHAAR_VERIFIER = "0x0000000000000000000000000000000000000000";
    const RealIdentityRegistry = await ethers.getContractFactory("RealIdentityRegistry");
    const registry = await RealIdentityRegistry.deploy(ANON_AADHAAR_VERIFIER);
    await registry.waitForDeployment();
    console.log(`RealIdentityRegistry deployed to: ${await registry.getAddress()}`);

    console.log("Deployment Complete!");
}

main().catch((error) => {
    console.error(error);
    process.exitCode = 1;
});
