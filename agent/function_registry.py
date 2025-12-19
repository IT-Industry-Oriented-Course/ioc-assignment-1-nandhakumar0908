from functions.search_patient import search_patient
from functions.check_insurance import check_insurance
from functions.find_slots import find_slots
from functions.book_appointment import book_appointment


FUNCTION_REGISTRY = {
    "search_patient": search_patient,
    "check_insurance": check_insurance,
    "find_slots": find_slots,
    "book_appointment": book_appointment,
}


def execute_function(function_name: str, **kwargs):
    if function_name not in FUNCTION_REGISTRY:
        raise ValueError(f"Function '{function_name}' is not allowed")

    func = FUNCTION_REGISTRY[function_name]
    return func(**kwargs)
