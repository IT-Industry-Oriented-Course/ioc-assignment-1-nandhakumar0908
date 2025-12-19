import re

def extract_intent(user_input: str):
    """
    Deterministic intent extraction.
    No JSON parsing.
    No hallucination.
    """

    text = user_input.lower()

  
    if "schedule" in text or "book" in text:
        action = "schedule_appointment"
    else:
        return None


    name_match = re.search(r"patient\s+([A-Z][a-z]+\s+[A-Z][a-z]+)", user_input)
    if not name_match:
        return None
    patient_name = name_match.group(1)

    
    departments = {
        "cardiology": "Cardiology",
        "neurology": "Neurology",
        "orthopedic": "Orthopedics",
        "dermatology": "Dermatology"
    }

    department = None
    for key, value in departments.items():
        if key in text:
            department = value
            break

    if not department:
        return None

    return {
        "patient_name": patient_name,
        "department": department,
        "action": action
    }
