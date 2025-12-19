def book_appointment(patient_id, department, slot):
    return {
        "status": "confirmed",
        "patient_id": patient_id,
        "department": department,
        "slot": slot
    }
