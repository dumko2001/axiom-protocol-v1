import sys
import os

# Add the sdk directory to the python path
sys.path.append(os.path.join(os.path.dirname(__file__), '../sdk'))

from axiom.agent import Agent
from axiom.wallet import Wallet

def main():
    print("--- Axiom Protocol: Chai Bot POC ---")
    
    # 1. Initialize Agent & Wallet
    # In a real app, private key would be securely loaded
    # Mock private key for demo
    private_key = "0x0000000000000000000000000000000000000000000000000000000000000001" 
    
    my_ai = Agent(model="gpt-4-mock")
    wallet = Wallet(private_key=private_key, insurance_stake=5000)
    
    print(f"Agent Initialized: {wallet.account.address}")
    print(f"Insurance Stake: ${wallet.insurance_stake}")
    
    # 2. Receive User Prompt
    user_prompt = "Get me a chai."
    print(f"\nUser Prompt: '{user_prompt}'")
    
    # 3. Generate Reasoning Trace
    print("Agent Thinking...")
    trace = my_ai.reason(user_prompt)
    print(f"Thought Process: {trace.thought_process}")
    print(f"Final Decision: {trace.final_decision}")
    print(f"Trace Hash: {trace.trace_hash}")
    
    # 4. Execute Transaction
    print("\nExecuting Transaction...")
    # Parse cost from decision (mock logic)
    cost = 5 
    action = trace.final_decision
    
    tx_hash = wallet.execute(action=action, cost=cost, trace_hash=trace.trace_hash)
    
    print(f"\nTransaction Verified: {tx_hash}")
    print("--- POC Complete ---")

if __name__ == "__main__":
    main()
