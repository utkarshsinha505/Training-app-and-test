from app.database import Base, SessionLocal, engine
from app.services.seed_service import run_startup_seed


def main():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        result = run_startup_seed(db)
        print("Seed completed:", result)
    finally:
        db.close()


if __name__ == "__main__":
    main()
