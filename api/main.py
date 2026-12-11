import fastapi
import uvicorn
import dotenv
import os
from pathlib import Path
import docker

from controllers.info_controller import InfoController
from services.info_service import InfoService
from repositories.info_repository import InfoRepository
from errors import geh

#loading env secret variables
dotenv.load_dotenv(Path(__file__).with_name(".env"))

HOST = os.getenv("API_HOST", "0.0.0.0")
PORT = int(os.getenv("API_PORT", "8000"))

app = fastapi.FastAPI() 

docker_client = docker.DockerClient(base_url="tcp://proxy:2375")

info_repository = InfoRepository(docker_client, "minecraft")
info_service = InfoService(info_repository)
info_controller = InfoController(app, info_service)

geh.register_exception_handlers(app)

if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT)
