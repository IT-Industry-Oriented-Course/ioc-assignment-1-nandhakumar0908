from pydantic import ValidationError

from agent.intent import extract_intent
from agent.function_registry import execute_function
from agent.logger import log_event
from schemas.appointment import AppointmentRequest


def run_agent(user_input: str, dry_run: bool = False):
    """
    Main agent orchestrator
    """

   
    log_event("request_received", {"input": user_input})

    
    intent = extract_intent(user_input)
    if not intent:
        log_event("intent_failed", {"input": user_input})
        return {"status": "failed", "reason": "Intent parsing failed"}

    
    try:
        appointment = AppointmentRequest(**intent)
    except ValidationError as e:
        log_event(
            "schema_validation_failed",
            {"intent": intent, "errors": e.errors()}
        )
        return {
            "status": "rejected",
            "reason": "Schema validation failed"
        }

   
    if dry_run:
        plan = {
            "action": "schedule_appointment",
            "patient_name": appointment.patient_name,
            "department": appointment.department,
            "planned_steps": [
                "search_patient",
                "check_insurance",
                "find_slots",
                "book_appointment"
            ],
            "status": "dry_run"
        }

        log_event("dry_run", plan)
        return plan

   
    patient = execute_function(
        "search_patient",
        name=appointment.patient_name
    )
    log_event(
        "function_called",
        {"function": "search_patient", "output": patient}
    )

    
    insurance = execute_function(
        "check_insurance",
        patient_id=patient["patient_id"]
    )
    log_event(
        "function_called",
        {"function": "check_insurance", "output": insurance}
    )

    if not insurance["eligible"]:
        log_event(
            "workflow_failed",
            {"reason": "Insurance not eligible"}
        )
        return {"status": "failed", "reason": "Insurance not eligible"}

 
    slots = execute_function(
        "find_slots",
        department=appointment.department
    )
    log_event(
        "function_called",
        {"function": "find_slots", "output": slots}
    )

    slot = slots[0]

    result = execute_function(
        "book_appointment",
        patient_id=patient["patient_id"],
        department=appointment.department,
        slot=slot
    )
    log_event(
        "function_called",
        {"function": "book_appointment", "output": result}
    )

   
    log_event("workflow_completed", result)

    return result
