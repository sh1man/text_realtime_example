from collections.abc import Iterable

from dishka import Provider, AsyncContainer, make_async_container
from fastapi import FastAPI, APIRouter

from text_realtime_example.entrypoint.config import Config


def create_app(lifespan, config: Config) -> FastAPI:
    return FastAPI(lifespan=lifespan)


def create_container(providers: Iterable[Provider], config: Config) -> AsyncContainer:
    return make_async_container(*providers, context={Config: config})


def configure_app(app: FastAPI, root_router: APIRouter, config: Config) -> None:
    app.include_router(root_router)
