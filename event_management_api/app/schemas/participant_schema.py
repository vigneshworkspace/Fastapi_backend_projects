from pydantic import BaseModel, EmailStr, Field

class ParticipantBase(BaseModel):
    name: str = Field(..., min_length=2, description="Full name of the participant")
    email: EmailStr = Field(..., description="Valid email address")
    event_id: int = Field(..., gt=0, description="ID of the event to register for")

class ParticipantCreate(ParticipantBase):
    pass

class ParticipantResponse(ParticipantBase):
    id: int

    class Config:
        from_attributes = True