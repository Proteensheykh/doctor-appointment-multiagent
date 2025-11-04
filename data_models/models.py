import re
from pydantic import BaseModel, Field, field_validator

class DateTimeModel(BaseModel):
    date_time: str = Field(description="Formatted date and time of the appointment", pattern=r"^\d{2}-\d{2}-\d{4} \d{2}:\d{2}$")
    
    @field_validator("date_time")
    def validate_date_time(cls, v):
        if not re.match(r"^\d{2}-\d{2}-\d{4} \d{2}:\d{2}$", v):
            raise ValueError("The date and time format should be dd-mm-yyyy hh:mm")
        return v


class DateModel(BaseModel):
    date: str = Field(description="Formatted date of the appointment", pattern=r"^\d{2}-\d{2}-\d{4}$")
    
    @field_validator("date")
    def validate_date(cls, v):
        if not re.match(r"^\d{2}-\d{2}-\d{4}$", v):
            raise ValueError("The date format should be dd-mm-yyyy")
        return v


class IdentificationNumberModel(BaseModel):
    id: int = Field(description="Identification number of the patient", pattern=r"^\d{7,8}$")
    
    @field_validator("id")
    def validate_identification_number(cls, v):
        if not re.match(r"^\d{7,8}$", v):
            raise ValueError("The identification number should be between 7 and 8 digits")
        return v

# Pydantic model for user query  
class UserQuery(BaseModel):
    id_number: int
    messages: str