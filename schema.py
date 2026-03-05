# schema.py

def get_account_memo_template(account_id):
    """Structured JSON for the account memo per assignment requirements[cite: 204]."""
    return {
        "account_id": account_id,
        "company_name": "Unknown",
        "business_hours": {"days": None, "start": None, "end": None, "timezone": "MST"},
        "office_address": None,
        "services_supported": [],
        "emergency_definition": [],
        "emergency_routing_rules": None,
        "non_emergency_routing_rules": None,
        "call_transfer_rules": {"timeout": 60, "fallback": None},
        "integration_constraints": [],
        "questions_or_unknowns": [],
        "notes": ""
    }

def get_agent_spec_template(account_id, version="v1"):
    """Retell Agent Spec following conversation hygiene requirements[cite: 220, 255]."""
    return {
        "agent_name": f"Clara Agent - {account_id}",
        "voice_style": "Basic Professional",
        "system_prompt": "",
        "key_variables": {"timezone": "MST"},
        "version": version
    }