from contextlib import asynccontextmanager

import uvicorn
from dishka import AsyncContainer
from dishka.integrations.fastapi import setup_dishka
from fastapi import FastAPI

from text_realtime_example.entrypoint.config import create_config
from text_realtime_example.entrypoint.ioc.registry import get_providers
from text_realtime_example.entrypoint.setup import create_app, configure_app, create_container
from text_realtime_example.presentation.root_router import root_router


def make_app() -> FastAPI:
    @asynccontextmanager
    async def lifespan(app: FastAPI):
        # Setup can be added here if needed
        yield
        await app.state.dishka_container.close()

    config = create_config()

    app: FastAPI = create_app(lifespan=lifespan, config=config)
    configure_app(app=app, root_router=root_router, config=config)
    base_container: AsyncContainer = create_container(
        providers=(*get_providers(),),
        config=config
    )

    setup_dishka(container=base_container, app=app)

    return app


if __name__ == '__main__':
    uvicorn.run("text_realtime_example.run:make_app", port=8081, log_level="info", factory=True, reload=True)
