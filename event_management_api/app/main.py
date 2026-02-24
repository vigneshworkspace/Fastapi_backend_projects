from fastapi import FastAPI
from app.controllers import event_controller, participant_controller
from app.middleware.cors_middleware import add_cors_middleware
import uvicorn

app = FastAPI()


add_cors_middleware(app)


app.include_router(event_controller.router)
app.include_router(participant_controller.router)

@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to the Event Management API!"
    }