import app.core.db as db
from typing import Dict, Optional

class ParticipantRepository:
    def create(self, participant_data: dict) -> dict:
        participant_id = db.participant_id_counter
        participant_data["id"] = participant_id
        db.participants_db[participant_id] = participant_data
        
        db.participant_id_counter += 1
        return participant_data

    def get_by_id(self, participant_id: int) -> Optional[dict]:
        return db.participants_db.get(participant_id)

    def get_by_email(self, email: str) -> Optional[dict]:
        for participant in db.participants_db.values():
            if participant["email"].lower() == email.lower():
                return participant
        return None

    def count_by_event(self, event_id: int) -> int:
        return sum(1 for p in db.participants_db.values() if p["event_id"] == event_id)