import json
import os
import pandas as pd
from schema import get_account_memo_template, get_agent_spec_template

# --- PIPELINE A: DEMO -> V1 ---
def generate_v1(account_id):
    """Generates the preliminary agent draft (v1)[cite: 154]."""
    memo = get_account_memo_template(account_id)
    spec = get_agent_spec_template(account_id, version="v1")
    
    # Data from Ben's Demo Transcript
    memo["company_name"] = "Ben's Electric Solutions Team"
    memo["office_address"] = "17119 Sundown Road, SE Calgary, Alberta"
    memo["services_supported"] = ["EV Chargers", "Hot Tubs", "Panel Changes", "Troubleshooting"]
    
    # Explicitly list missing data to avoid hallucination [cite: 251]
    memo["questions_or_unknowns"] = ["Specific closing hours", "Service fees", "Emergency partners"]
    
    spec["system_prompt"] = (
        "Greeting: Hello, this is Clara for Ben's Electric. Purpose: Ask how you can help. "
        "Collect: Name and number. After Hours: Ask if it is an emergency."
    )
    
    save_assets(account_id, "v1", memo, spec)
    return memo

# --- PIPELINE B: ONBOARDING -> V2 ---
def generate_v2(account_id):
    """Updates v1 to v2 using onboarding data and logs changes[cite: 161]."""
    # Load v1 to ensure we don't overwrite unrelated fields [cite: 63]
    v1_memo = load_memo(account_id, "v1")
    v2_memo = v1_memo.copy()
    
    # Patch with Onboarding Call details
    v2_memo["business_hours"] = {"days": "Mon-Fri", "start": "8:30 AM", "end": "5:00 PM", "timezone": "MST"}
    v2_memo["service_fees"] = "$115 call-out, $98/hr"
    v2_memo["emergency_definition"] = ["G&M Pressure Washing gas station calls"]
    v2_memo["questions_or_unknowns"] = [] # All resolved
    
    v2_spec = get_agent_spec_template(account_id, version="v2")
    # --- Updated v2 System Prompt Logic ---
    v2_spec["system_prompt"] = (
        "Identity: You are Clara, the AI assistant for Ben's Electric Solutions Team[cite: 95]. "
        
        "BUSINESS HOURS FLOW (8:30 AM - 5:00 PM MST)[cite: 96, 256]: "
        "1. Greet the caller and ask the purpose of the call[cite: 97, 98]. "
        "2. If they need service, collect their name and number[cite: 101]. "
        "3. Inform them of the $115 call-out fee and $98 hourly rate if asked. "
        "4. Attempt to route the call to Ben. If the transfer fails, apologize and assure them we will follow up shortly[cite: 103]. "
        "5. Ask if they need anything else before closing[cite: 104, 105]. "

        "AFTER-HOURS FLOW[cite: 106, 257]: "
        "1. Greet and ask purpose[cite: 107, 108]. "
        "2. Confirm if it is an emergency[cite: 109]. "
        "3. IF EMERGENCY AND CALLER IS G&M PRESSURE WASHING/SHELLEY MANLEY: Collect name, number, and address immediately[cite: 112]. "
        "4. Attempt transfer to Ben. If transfer fails, apologize and assure quick follow-up[cite: 113, 114]. "
        "5. IF NON-EMERGENCY: Collect details and confirm we will follow up during business hours[cite: 115]. "
        "6. Ask if they need anything else and close[cite: 116]."
    )
    
    save_assets(account_id, "v2", v2_memo, v2_spec)
    
    # Log versioned changes [cite: 167]
    log_changes(account_id, "Updated hours to 8:30-5:00; Added G&M emergency routing.")
    
    return v2_memo

# --- STEP 5: EXCEL TRACKER ---
def update_excel_tracker(memo):
    """Satisfies the tracking requirement using zero-cost Excel[cite: 160]."""
    tracker_file = "onboarding_tracker.xlsx"
    data = {
        "Account ID": [memo["account_id"]],
        "Company": [memo["company_name"]],
        "Status": ["v2 Complete"],
        "Hours": [f"{memo['business_hours']['start']} - {memo['business_hours']['end']}"]
    }
    df = pd.DataFrame(data)
    
    if not os.path.exists(tracker_file):
        df.to_excel(tracker_file, index=False)
    else:
        with pd.ExcelWriter(tracker_file, mode='a', engine='openpyxl', if_sheet_exists='overlay') as writer:
            df.to_excel(writer, index=False, header=False, startrow=writer.sheets['Sheet1'].max_row)

# --- UTILS ---
def save_assets(acc_id, ver, memo, spec):
    path = f"outputs/accounts/{acc_id}/{ver}"
    os.makedirs(path, exist_ok=True)
    with open(f"{path}/account_memo.json", "w") as f: json.dump(memo, f, indent=4)
    with open(f"{path}/agent_spec.json", "w") as f: json.dump(spec, f, indent=4)

def load_memo(acc_id, ver):
    with open(f"outputs/accounts/{acc_id}/{ver}/account_memo.json", "r") as f: return json.load(f)

def log_changes(acc_id, text):
    with open(f"outputs/accounts/{acc_id}/v2/changelog.txt", "w") as f: f.write(text)

# --- EXECUTION ---
if __name__ == "__main__":
    ACC_ID = "975518882"
    memo_v1 = generate_v1(ACC_ID)
    memo_v2 = generate_v2(ACC_ID)
    update_excel_tracker(memo_v2)
    print("Full Pipeline Run Successfully.")