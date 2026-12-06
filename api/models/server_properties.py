from pydantic import BaseModel


class ServerProperties(BaseModel):

    difficulty: str | None
    mode: str | None
    seed: str | None
    max_players: int | None


