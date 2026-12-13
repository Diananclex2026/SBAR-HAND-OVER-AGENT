# SBAR Handover Agent - by Diana Sakala, RN
# AI drafts, nurse approves

from dataclasses import dataclass

@dataclass
class HandoverState:
    patient_id: str
    vitals: dict = None
    allergies: str = ""
    sbar_draft: str = ""
    status: str = "started"

def get_vitals(patient_id):
    # READ tool - safe
    return {"HR": 120, "BP": "90/60", "SpO2": 93}

def get_allergies(patient_id):
    # READ tool - safe
    return "Penicillin"

def guardian_check(tool_name):
    if tool_name in ["prescribe_drug", "delete_record"]:
        return "BLOCKED"
    if tool_name == "send_handover":
        return "NEEDS HUMAN APPROVAL"
    return "ALLOWED"

# Test run
state = HandoverState(patient_id="P-101")
state.vitals = get_vitals("P-101")
state.allergies = get_allergies("P-101")
print(f"Vitals: {state.vitals}")
print(f"Allergies: {state.allergies}")
print(f"Guardian for send: {guardian_check('send_handover')}")
print("Draft SBAR: Patient tachycardic + hypotensive - flag deterioration, doctor review in 30 mins")
print("Status: PAUSED for nurse approval - AI did NOT send automatically")