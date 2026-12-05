from pydantic import BaseModel


class ServerProperties(BaseModel):

    name: str
    status: str
    uptime: str


