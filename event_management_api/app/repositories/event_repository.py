import app.core.db as db
from typing import List, Optional

class EventRepository:
    def create(self, event_data: dict) -> dict:
        event_id = db.event_id_counter
        event_data["id"] = event_id
        db.events_db[event_id] = event_data
        
        db.event_id_counter += 1
        return event_data

    def get_all(self) -> List[dict]:
        return list(db.events_db.values())

    def get_by_id(self, event_id: int) -> Optional[dict]:
        return db.events_db.get(event_id)

    def get_by_location(self, location: str) -> List[dict]:
        return [
            event for event in db.events_db.values() 
            if event["location"].lower() == location.lower()
        ]

    def get_by_name(self, name: str) -> Optional[dict]:
        for event in db.events_db.values():
            if event["name"].lower() == name.lower():
                return event
        return None