from fastapi import FastAPI
from api.upload_resume import router as upload_resume_router
from database import database , create_resume_table

app = FastAPI()


@app.on_event("startup")
async def startup_event():
    await database.connect()
    await create_resume_table()


@app.on_event("shutdown")
async def shutdown_event():
    await database.disconnect()


app.include_router(upload_resume_router)


@app.get("/")
async def root():
    return {"message": "Hello World"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
    
    