from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import hcps, interactions, materials, chat
from .seed import seed_db

Base.metadata.create_all(bind=engine)
seed_db()

app = FastAPI(title="HCP Interaction API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(hcps.router)
app.include_router(interactions.router)
app.include_router(materials.router)
app.include_router(chat.router)

@app.get("/")
def read_root():
    return {"status": "ok"}
