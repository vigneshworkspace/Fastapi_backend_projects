from app.repositories.participant_repository import ParticipantRepository
from app.repositories.event_repository import EventRepository

class ParticipantService:
    def __init__(self, participant_repository: ParticipantRepository, event_repository: EventRepository):
        self.participant_repository = participant_repository
        self.event_repository = event_repository

    def register_participant(self, participant_data: dict) -> dict:
        event_id = participant_data["event_id"]
        
        event = self.event_repository.get_by_id(event_id)
        if not event:
            raise ValueError(f"Event with ID {event_id} does not exist.")

        existing_participant = self.participant_repository.get_by_email(participant_data["email"])
        if existing_participant:
            raise ValueError(f"Email '{participant_data['email']}' is already registered.")

        current_participants_count = self.participant_repository.count_by_event(event_id)
        if current_participants_count >= event["capacity"]:
            raise ValueError(f"Event '{event['name']}' has reached its maximum capacity of {event['capacity']}.")

        return self.participant_repository.create(participant_data)

    def get_participant(self, participant_id: int) -> dict:
        participant = self.participant_repository.get_by_id(participant_id)
        if not participant:
            raise ValueError(f"Participant with ID {participant_id} not found.")
        return participant