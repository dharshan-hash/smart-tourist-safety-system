from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

import asyncio
import os

from .simulator import tourists, update_tourists


app = FastAPI()


# Allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# HOME
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "Smart Tourist Safety Monitoring System is running!"
    }


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

@app.get("/dashboard/")
def dashboard():

    frontend_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "frontend",
        "index.html"
    )

    return FileResponse(frontend_path)


# --------------------------------------------------
# TOURIST DATA
# --------------------------------------------------

@app.get("/tourists")
def get_tourists():

    update_tourists()

    return {
        "tourists": tourists
    }


# --------------------------------------------------
# WEBSOCKET
# --------------------------------------------------

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    print("WebSocket client connected")

    try:

        while True:

            # Update simulated IoT data
            update_tourists()

            # Send tourist information
            await websocket.send_json({
                "tourists": tourists
            })

            # Update every 2 seconds
            await asyncio.sleep(2)

    except Exception as e:

        print("WebSocket disconnected:", e)