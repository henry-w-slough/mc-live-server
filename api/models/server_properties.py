from pydantic import BaseModel


class ServerProperties(BaseModel):
    version: str | None
    motd: str | None
    max_players: int | None
    difficulty: str | None
    mode: str | None


