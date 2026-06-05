from database import SessionFactory
from models import GameResultSnake, GameResultDodge

def save_game_result_snake(score, user, duration, won, food_eaten, powerups_eaten, date_played):
    with SessionFactory() as session:
        result = GameResultSnake(
            game_name="Snake game",
            food_eaten=food_eaten,
            user = user,
            powerups_eaten=powerups_eaten,
            won=won,
            score=score,
            duration_seconds=duration,
            date_played=date_played
        )
        session.add(result)
        session.commit()
    print("Salvare facuta")

def save_game_result_dodge(score,user, duration, won, powerups_unlocked, date_played):
    with SessionFactory() as session:
        result = GameResultDodge(
            game_name="Dodge Game",
            powerups_unlocked=powerups_unlocked,
            user = user,
            won=won,
            score=score,
            duration_seconds=duration,
            date_played=date_played
        )
        session.add(result)
        session.commit()
    print("Salvare facuta")
