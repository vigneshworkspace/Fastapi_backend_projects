from app.repositories.event_repository import EventRepository

class EventService:
    def __init__(self, event_repository: EventRepository):
        self.event_repository = event_repository

    def create_event(self, event_data: dict) -> dict:
        existing_event = self.event_repository.get_by_name(event_data["name"])
        if existing_event:
            raise ValueError(f"An event with the name '{event_data['name']}' already exists.")
        
        return self.event_repository.create(event_data)

    def get_all_events(self) -> list:
        return self.event_repository.get_all()

    def get_event_by_id(self, event_id: int) -> dict:
        event = self.event_repository.get_by_id(event_id)
        if not event:
            raise ValueError(f"Event with ID {event_id} not found.")
        return event

    def get_events_by_location(self, location: str) -> list:
        return self.event_repository.get_by_location(location)