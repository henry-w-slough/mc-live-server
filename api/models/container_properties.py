from pydantic import BaseModel


class ContainerProperties(BaseModel):

    id: str
    name: str
    image: str
    created: str
    status: str
