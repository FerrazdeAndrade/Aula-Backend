from fastapi import FastAPI

from APP.routes.user_router import router as user_router

app = FastAPI()

app.include_router(user_router)

@app.get("/")
def home():

    return {
        "message": "API FastAPI com MongoDB"
    }