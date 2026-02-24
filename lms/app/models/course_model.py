"""Course data model."""


class Course:
    """Represents a Course entity."""

    def __init__(self, id: int, title: str, duration: int):
        self.id = id
        self.title = title
        self.duration = duration

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "duration": self.duration,
        }
