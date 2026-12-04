from repositories.info_repository import InfoRepository


class InfoService:

    def __init__(self, repository: InfoRepository):
        self.repository = repository