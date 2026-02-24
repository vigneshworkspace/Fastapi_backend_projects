from pydantic import BaseModel, Field

class EventBase(BaseModel):
    name: str = Field(..., min_length=3, description="Name of the event")
    location: str = Field(..., min_length=2, description="Location of the event")
    capacity: int = Field(..., gt=0, description="Maximum capacity of the event")

class EventCreate(EventBase):
    pass

class EventResponse(EventBase):
    id: int

    class Config:
        from_attributes = True