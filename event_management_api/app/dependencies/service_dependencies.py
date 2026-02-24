from app.repositories.event_repository import EventRepository
from app.repositories.participant_repository import ParticipantRepository
from app.services.event_services import EventService
from app.services.participant_service import ParticipantService

event_repository = EventRepository()
participant_repository = ParticipantRepository()

def get_event_service() -> EventService:
    return EventService(event_repository=event_repository)

def get_participant_service() -> ParticipantService:
    return ParticipantService(
        participant_repository=participant_repository,
        event_repository=event_repository
    )