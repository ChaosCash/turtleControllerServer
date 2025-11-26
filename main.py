from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import asyncio


app = FastAPI()

map_updates = []


class MapUpdate(BaseModel):
    map: dict
    turtleUUID: int


@app.post("/post_map_updates")
async def sending_map_updates(request: MapUpdate):
    map_updates.append(request)


@app.get("/get_map_updates")
async def get_map_updates():
    updates = map_updates
    map_updates.clear()
    return updates

