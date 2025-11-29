import sys
import os
import time
from typing import Optional

# Add the sdk directory to the python path
sys.path.append(os.path.join(os.path.dirname(__file__), '../sdk'))
# Add examples directory to import bots if needed, or we re-implement the orchestration logic here using the classes
sys.path.append(os.path.join(os.path.dirname(__file__), '../examples'))

from axiom.wallet import Wallet
from axiom.agent import Agent
from web3 import Web3

# Mock Imports for Agents (In a real app, these would be imported from a package)
# Since the bots in examples/ are scripts, I will dynamically import or just re-use the logic pattern.
# For better architecture, I should have made them classes. 
# I will assume standard Agent usage here.

class AxiomInterface:
    def __init__(self):
        self.wallet: Optional[Wallet] = None
        self.identity_verified = False
        print("[System] Axiom Portal Initialized.")

    def authenticate(self, provider: str = "google"):
        print(f"\n[Auth] Authenticating with {provider}...")
        time.sleep(1)
        # Simulate MPC Key Generation
        # In reality: This would contact a TEE/MPC node to get a key share
        # We generate a fresh key for this session
        from eth_account import Account
        key = Account.create().key.hex()
        
        # Initialize Wallet with 0 balance initially
        self.wallet = Wallet(private_key=key, insurance_stake=0)
        print(f"[Auth] Success. Wallet Created: {self.wallet.account.address}")
        return self.wallet

    def kyc_link(self, aadhaar_hash: str):
        if not self.wallet:
            raise Exception("Wallet not authenticated")
        
        print(f"\n[KYC] Linking Identity (Hash: {aadhaar_hash[:10]}...)...")
        time.sleep(1)
        # Simulate Registry Call
        self.identity_verified = True
        print("[KYC] ✅ Identity Verified & Linked (Soulbound).")

    def fiat_onramp(self, amount_inr: int):
        if not self.wallet:
            raise Exception("Wallet not authenticated")
            
        print(f"\n[Bank] Processing UPI Payment: ₹{amount_inr}")
        time.sleep(1)
        
        # Conversion Rate: 1 USD = 83 INR (approx)
        amount_usdc = int(amount_inr / 83)
        
        # Credit the wallet object (Mocking on-chain balance update)
        # We don't have a 'balance' field in Wallet, but we can assume it's managed on-chain.
        # For the simulation, we'll just print it.
        print(f"[Bank] Swapped ₹{amount_inr} -> {amount_usdc} USDC")
        print(f"[Chain] {amount_usdc} USDC minted to {self.wallet.account.address}")
        
        # We update the insurance stake just to show 'funds' available for the agent
        # In reality, stake is separate from spendable balance, but for this POC:
        self.wallet.insurance_stake += amount_usdc 

    def hire_agent(self, agent_type: str):
        if not self.wallet:
            raise Exception("Wallet not authenticated")
        if not self.identity_verified:
            print("⚠️ WARNING: Identity not verified. Agent may be restricted.")
            
        print(f"\n[Marketplace] Hiring '{agent_type}'...")
        
        # Orchestrate the Agent
        if agent_type == "Tatkal Bot":
            self._run_tatkal_flow()
        elif agent_type == "Cricket Bot":
            self._run_cricket_flow()
        else:
            print("Agent not found.")

    def _run_tatkal_flow(self):
        print("--- Initializing Tatkal Bot ---")
        # Re-using the logic from tatkal_bot.py but integrated
        my_ai = Agent(model="gpt-4-turbo-speed")
        
        # Simulate Time Check
        current_time = "10:00:01"
        task = f"Check time {current_time}. If >= 10:00:00, Book Ticket."
        
        trace = my_ai.reason(task)
        # Mocking the decision for the demo
        trace.thought_process = f"Current time {current_time} is >= 10:00:00. Window OPEN."
        trace.final_decision = "EXECUTE"
        trace.trace_hash = Web3.keccak(text=task + trace.thought_process + trace.final_decision).hex()
        
        print(f"[Agent] Thought: {trace.thought_process}")
        print(f"[Agent] Decision: {trace.final_decision}")
        
        if trace.final_decision == "EXECUTE":
            tx_hash = self.wallet.buy_voucher(brand="IRCTC", amount=2000, trace_hash=trace.trace_hash)
            print(f"[Portal] ✅ Booking Complete. Tx: {tx_hash}")

    def _run_cricket_flow(self):
        print("--- Initializing Cricket Bot ---")
        my_ai = Agent(model="gpt-4-analyst")
        
        # Mock Data
        match_state = { "team": "India", "score": 250, "wickets": 3 }
        task = f"Analyze match state: {match_state}."
        
        trace = my_ai.reason(task)
        trace.thought_process = "India score 250 > 200. Wickets safe. High probability of win."
        trace.final_decision = "BET_HIGH"
        trace.trace_hash = Web3.keccak(text=task + trace.thought_process + trace.final_decision).hex()
        
        print(f"[Agent] Thought: {trace.thought_process}")
        print(f"[Agent] Decision: {trace.final_decision}")
        
        if trace.final_decision == "BET_HIGH":
            tx_hash = self.wallet.buy_voucher(brand="DREAM11", amount=100, trace_hash=trace.trace_hash)
            print(f"[Portal] ✅ Bet Placed. Tx: {tx_hash}")

def main():
    print("==========================================")
    print("       THE AXIOM PORTAL (v1.0)        ")
    print("==========================================\n")
    
    app = AxiomInterface()
    
    # Step 1: Login
    app.authenticate(provider="google")
    
    # Step 2: KYC
    app.kyc_link(aadhaar_hash="0x_aadhaar_zk_proof_hash")
    
    # Step 3: Add Money
    app.fiat_onramp(amount_inr=200000) # ~2400 USDC
    
    # Step 4: Hire Agent
    app.hire_agent("Tatkal Bot")
    
    print("\n==========================================")
    print("       DEMO COMPLETE        ")
    print("==========================================")

if __name__ == "__main__":
    main()
