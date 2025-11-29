import sys
import os
import json

# Add the sdk directory to the python path
sys.path.append(os.path.join(os.path.dirname(__file__), '../sdk'))

from axiom.agent import Agent
from axiom.wallet import Wallet
from web3 import Web3

def get_match_score():
    # Mock Oracle
    return { "team": "India", "score": 250, "wickets": 3 }

def main():
    print("--- Axiom Protocol: Cricket Bot (Data Oracle) ---")
    
    # 1. Initialize
    private_key = "0x0000000000000000000000000000000000000000000000000000000000000003"
    my_ai = Agent(model="gpt-4-turbo")
    wallet = Wallet(private_key=private_key, insurance_stake=5000)
    
    # 2. Get External Data
    match_state = get_match_score()
    print(f"Oracle Data Received: {json.dumps(match_state)}")
    
    # 3. Agent Reasoning
    task = f"Analyze match state: {json.dumps(match_state)}. If score > 200 and wickets < 5, Place Bet."
    
    # Subclassing/Overriding for POC logic since base Agent is static
    trace = my_ai.reason(task)
    
    # Implementing the specific logic requested
    score = match_state["score"]
    wickets = match_state["wickets"]
    
    if score > 200 and wickets < 5:
        decision = "BET_HIGH"
        thought = f"India score {score} > 200 and wickets {wickets} < 5. Momentum is strong."
    else:
        decision = "HOLD"
        thought = "Conditions not met."
        
    trace.thought_process = thought
    trace.final_decision = decision
    trace.trace_hash = Web3.keccak(text=task + thought + decision).hex()
    
    print(f"Thought: {trace.thought_process}")
    print(f"Decision: {trace.final_decision}")
    print(f"Trace Hash: {trace.trace_hash}")
    
    # 4. Execute
    if decision == "BET_HIGH":
        # Buying a Dream11 Voucher
        tx_hash = wallet.buy_voucher(brand="DREAM11", amount=100, trace_hash=trace.trace_hash)
        print(f"Bet Placed via Voucher. Tx: {tx_hash}")

if __name__ == "__main__":
    main()
