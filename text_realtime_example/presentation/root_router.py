from fastapi import APIRouter

from text_realtime_example.presentation.endpoints.text import text_router

root_router = APIRouter()

root_sub_routers = (text_router,)

for router in root_sub_routers:
    root_router.include_router(router)
