import asyncio
import logging

from dishka import FromDishka
from dishka.integrations.fastapi import inject
from fastapi import APIRouter
from starlette.websockets import WebSocket, WebSocketDisconnect

from text_realtime_example.presentation.connections.ws_connection_manager import WsConnectionManager

text_router = APIRouter()
logger = logging.getLogger(__name__)


@text_router.websocket("/text")
@inject
async def text_endpoint(
    websocket: WebSocket,
    manager: FromDishka[WsConnectionManager],
):
    await manager.connect(websocket)
    queue: asyncio.Queue[str] = asyncio.Queue()

    async def receiver():
        try:
            while True:
                message = await websocket.receive_text()
                await queue.put(message)
        except WebSocketDisconnect:
            logger.info("WebSocket disconnected in receiver")

    async def sender():
        try:
            while True:
                message = await queue.get()
                await websocket.send_json({"text": message})
        except WebSocketDisconnect:
            pass
        except Exception as e:
            logger.exception("Error sending message")

    receive_task = asyncio.create_task(receiver())
    send_task = asyncio.create_task(sender())

    try:
        await asyncio.gather(receive_task, send_task)
    except Exception as e:
        logger.exception("Error in websocket task")
    finally:
        receive_task.cancel()
        send_task.cancel()
        manager.disconnect(websocket)
