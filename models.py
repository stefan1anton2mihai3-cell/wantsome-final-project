from sqlalchemy import Integer, String, Float, Boolean, DateTime
from datetime import datetime 
from sqlalchemy.orm import (
    DeclarativeBase, Mapped, mapped_column
)

class Base(DeclarativeBase):
    pass

class GameResultSnake(Base):
    __tablename__ = 'game_results_snake_game'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    game_name: Mapped[str] = mapped_column(String)
    user: Mapped[str] = mapped_column(String)

    food_eaten: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    powerups_eaten: Mapped[int] = mapped_column(Integer, nullable=True, default=0)
    won: Mapped[bool] = mapped_column(Boolean)
    score: Mapped[int] = mapped_column(Integer, nullable=True)
    duration_seconds: Mapped[float] = mapped_column(Float)
    
    date_played: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

class GameResultDodge(Base):
    __tablename__ = 'game_results_dodge_game'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    game_name: Mapped[str] = mapped_column(String)
    user: Mapped[str] = mapped_column(String)

    powerups_unlocked: Mapped[int] = mapped_column(Integer, nullable=True, default=0)
    won: Mapped[bool] = mapped_column(Boolean)
    score: Mapped[int] = mapped_column(Integer, nullable=False)
    duration_seconds: Mapped[float] = mapped_column(Float)
    
    date_played: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
