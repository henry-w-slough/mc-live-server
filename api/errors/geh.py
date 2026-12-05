from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from docker.errors import NotFound, APIError


def register_exception_handlers(app: FastAPI):
    

    @app.exception_handler(RequestValidationError)
    async def validation_exception(request: Request, exc: RequestValidationError):
        return JSONResponse(status_code=422, content={"error": "The HTTP request given is formatted incorrectly or provides incorrect data and could not be read."})

    @app.exception_handler(NotFound)
    async def docker_not_found(request: Request, exc: NotFound):
        return JSONResponse(status_code=404, content={"error": "A container that was attempted for access was not found."})

    @app.exception_handler(APIError)
    async def docker_api_error(request: Request, exc: NotFound):
        return JSONResponse(status_code=404, content={"error": "An error was raised when attemping to access a container."})

    @app.exception_handler(Exception)
    async def general_exception(request: Request, exc: Exception):
        return JSONResponse(status_code=500, content={"error": "Unhandled exception occurred."})