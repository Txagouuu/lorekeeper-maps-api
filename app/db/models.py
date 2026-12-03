from sqlalchemy import String,JSON,create_engine
from sqlalchemy.orm import Mapped, mapped_column,declarative_base, sessionmaker
from app.core.core import Base

class MapDB(Base):
    __tablename__ = "maps"
    id: Mapped[str] = mapped_column(String, primary_key=True, index=True)
    state_data: Mapped[dict] = mapped_column(JSON, nullable=False)