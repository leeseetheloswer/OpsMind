from fastapi import FastAPI

from app.api import ops_routes

app = FastAPI()
app.include_router(ops_routes.router)



@app.get("/")
async def root():
    return {"message": "OpsMind start."}