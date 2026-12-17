from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, SessionLocal, engine
from app.routers import activity, admin, auth, quizzes, trainee
from app.services.seed_service import run_startup_seed

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    if settings.AUTO_SEED_ON_STARTUP:
        db = SessionLocal()
        try:
            seed_summary = run_startup_seed(db)
            logger.info("Startup seed completed: %s", seed_summary)
        finally:
            db.close()
    yield


app = FastAPI(
    title="SAP Training & Assessment Portal API",
    version="1.0.0",
    description="Corporate SAP Joule and SAP BTP & Clean Core Training and Assessment Portal",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(trainee.router)
app.include_router(quizzes.router)
app.include_router(activity.router)
app.include_router(admin.router)


@app.get("/api/health")
def health_check():
    return {"status": "ok", "service": "sap-training-portal-api"}
