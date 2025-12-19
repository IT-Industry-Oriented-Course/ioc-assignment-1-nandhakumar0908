from pydantic import BaseModel, Field
from typing import Literal

class AppointmentRequest(BaseModel):
    resourceType: Literal["Appointment"] = "Appointment"

    patient_name: str = Field(
        ..., min_length=3, description="Patient full name"
    )

    department: Literal[
        "Cardiology",
        "Neurology",
        "Orthopedics",
        "Dermatology"
    ]

    action: Literal["schedule_appointment"]
