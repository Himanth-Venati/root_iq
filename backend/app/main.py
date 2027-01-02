"""FastAPI application factory and initial plant/telemetry API."""
import os
from collections.abc import Generator
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from app.models import Base, Plant, TelemetryReading
from app.schemas import PlantCreate, PlantRead, TelemetryCreate, TelemetryRead


def create_app(database_url: str | None = None) -> FastAPI:
    url = database_url or os.getenv("ROOTIQ_DATABASE_URL", "sqlite:///./rootiq.db")
    connect_args = {"check_same_thread": False} if url.startswith("sqlite") else {}
    engine = create_engine(url, connect_args=connect_args, pool_pre_ping=True)
    session_factory = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        Base.metadata.create_all(bind=engine)
        yield
        engine.dispose()

    app = FastAPI(
        title="RootIQ API",
        version="0.1.0",
        description="Plant registry and sensor telemetry API for the RootIQ prototype.",
        lifespan=lifespan,
    )

    def get_session() -> Generator[Session, None, None]:
        with session_factory() as session:
            yield session

    @app.get("/health", tags=["system"])
    def health() -> dict[str, str]:
        return {"status": "ok", "service": "rootiq-api"}

    @app.post("/api/v1/plants", response_model=PlantRead, status_code=201, tags=["plants"])
    def create_plant(payload: PlantCreate, session: Session = Depends(get_session)) -> Plant:
        plant = Plant(**payload.model_dump())
        session.add(plant)
        session.commit()
        session.refresh(plant)
        return plant

    @app.get("/api/v1/plants", response_model=list[PlantRead], tags=["plants"])
    def list_plants(session: Session = Depends(get_session)) -> list[Plant]:
        return list(session.scalars(select(Plant).order_by(Plant.id)))

    @app.get("/api/v1/plants/{plant_id}", response_model=PlantRead, tags=["plants"])
    def get_plant(plant_id: int, session: Session = Depends(get_session)) -> Plant:
        plant = session.get(Plant, plant_id)
        if plant is None:
            raise HTTPException(status_code=404, detail="Plant not found")
        return plant

    @app.post(
        "/api/v1/telemetry",
        response_model=TelemetryRead,
        status_code=201,
        tags=["telemetry"],
    )
    def create_telemetry(
        payload: TelemetryCreate, session: Session = Depends(get_session)
    ) -> TelemetryReading:
        if session.get(Plant, payload.plant_id) is None:
            raise HTTPException(status_code=404, detail="Plant not found")
        reading = TelemetryReading(**payload.model_dump())
        session.add(reading)
        session.commit()
        session.refresh(reading)
        return reading

    @app.get(
        "/api/v1/plants/{plant_id}/telemetry",
        response_model=list[TelemetryRead],
        tags=["telemetry"],
    )
    def list_plant_telemetry(
        plant_id: int,
        limit: int = Query(default=100, ge=1, le=1000),
        session: Session = Depends(get_session),
    ) -> list[TelemetryReading]:
        if session.get(Plant, plant_id) is None:
            raise HTTPException(status_code=404, detail="Plant not found")
        statement = (
            select(TelemetryReading)
            .where(TelemetryReading.plant_id == plant_id)
            .order_by(TelemetryReading.observed_at.desc())
            .limit(limit)
        )
        return list(session.scalars(statement))

    return app


app = create_app()
