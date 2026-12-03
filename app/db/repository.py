from uuid import UUID
from app.core.core import SessionLocal
from app.db.models import MapDB
from app.schemas.map import MapState

def save_map_to_db(map_id:UUID,map_state:MapState) -> bool:
    """Persiste o estado do mapa no banco de dados."""
    
    db = SessionLocal()

    try:
        db_map = db.query(MapDB).filter(MapDB.id == str(map_id)).first()
        if not db_map:
            return False

        db_map.state_data = map_state.model_dump(mode="json")
        db.commit()
        return True
    finally:
        db.close()


def load_map_from_db(map_id: UUID) -> MapState | None:
    """Busca o mapa no SQLite e reconstrói o schema Pydantic."""
    db = SessionLocal()
    try:
        db_map = db.query(MapDB).filter(MapDB.id == str(map_id)).first()
        if not db_map:
            return None
        return MapState.model_validate(db_map.state_data)
    finally:
        db.close()