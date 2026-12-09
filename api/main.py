import fastapi
import uvicorn
import dotenv
import os
from pathlib import Path
import docker
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from controllers.info_controller import InfoController
from services.info_service import InfoService
from repositories.info_repository import InfoRepository
from errors import geh

#loading env secret variables
dotenv.load_dotenv(Path(__file__).with_name(".env"))

HOST = os.getenv("API_HOST", "0.0.0.0")
PORT = int(os.getenv("API_PORT", "8000"))

#Setting origins allowed to make requests through the environment variable.
FRONTEND_ORIGINS = [
    origin.strip()
    for origin in os.getenv("FRONTEND_ORIGINS", "http://127.0.0.1:5500").split(",")
    if origin.strip()
]

app = fastapi.FastAPI() 

#using the cors middleware to allow cross-domain requests.
#this is useful for the frontend, when the website might not be hosted from the same provider as the backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=FRONTEND_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)

docker_client = docker.DockerClient(base_url="tcp://proxy:2375")

info_repository = InfoRepository(docker_client, "minecraft")
info_service = InfoService(info_repository)
info_controller = InfoController(app, info_service)

geh.register_exception_handlers(app)

#attaching the info.html webpage to the endpoints needed
app.mount(
    "/assets",
    StaticFiles(
        directory=Path(__file__).resolve().parent.parent / "frontend" / "assets"
    ),
    name="assets",
)
app.mount(
    "/",
    StaticFiles(directory=Path(__file__).with_name("static"), html=True),
    name="static",
)

if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT)
