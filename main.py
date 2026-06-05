
from database import engine, SessionFactory
from models import Base, GameResultSnake, GameResultDodge
from sqlalchemy.orm import Session
from fastapi.responses import HTMLResponse
from fastapi.responses import Response
import subprocess

#cream fisierul game_stats.db unde va fi stocata baza de date pentru jocuri
Base.metadata.create_all(bind=engine)
print("Tables created")


#Fast API
from fastapi import FastAPI, Depends

app = FastAPI() #cream aplicatia


#Dependency
def get_db():
    db = SessionFactory()
    try:
        yield db
    finally:
        db.close()


#HOME_PAGE cu HTML
@app.get("/", response_class=HTMLResponse)
def home():
    return '''
            <!DOCTYPE html>
        <html>
        <head>
            <title>Game Menu</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    padding: 2rem;
                    align-items: center;
                    height: 100vh;
                }

                .menu {
                    background: white;
                    padding: 2rem;
                    border-radius: 10px;
                    text-align: center;
                    box-shadow: 0 2px 8px rgba(0,0,0,.15);
                }

                h1 {
                    margin-bottom: 1.5rem;
                    background-color: white;
                    color: red;
                }

                h2 {
                    margin-bottom: 1.5rem;
                }

                a {
                    display: block;
                    margin: 1rem;
                    padding: 1rem;
                    background: #1976d2;
                    color: white;
                    text-decoration: none;
                    border-radius: 6px;
                }

                .snake-btn {
                    background: #2e7d32;
                }

                .snake-btn:hover {
                    background: #1b5e20;
                }

                .dodge-btn {
                    background: #ef6c00;
                }

                .dodge-btn:hover {
                    background: #bf5300;
                }
            </style>
            </head>
            <body>
                <div class="menu">

                    <h1>Ștefan's Arcade</h1>
                    <h2>Choose a game</h2>

                    <a class="snake-btn" href="/start-snake">Start Snake Game</a>
                    <a class="dodge-btn" href="/start-dodge">Start Dodge Game</a>
                </div>
        </body>
        </html>
    '''

#start_snake and Game over page with HTML for snake_game
@app.get("/start-snake", response_class=HTMLResponse)
def start_snake_and_game_over_page():
    subprocess.run(["python", "snake_game.py"])

    #alte butoane
    return '''  
            <!DOCTYPE html>
        <html>
        <head>
            <title>Game Over</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    padding: 2rem;
                    align-items: center;
                    height: 100vh;
                }

                .menu {
                    background: white;
                    padding: 2rem;
                    border-radius: 10px;
                    text-align: center;
                    box-shadow: 0 2px 8px rgba(0,0,0,.15);
                }

                h1 {
                    margin-bottom: 1.5rem;
                }

                a {
                    display: block;
                    margin: 1rem;
                    padding: 1rem;
                    background: #1976d2;
                    color: white;
                    text-decoration: none;
                    border-radius: 6px;
                }

                a:hover {
                    background: #125aa0;
                }
            </style>
        </head>
        <body>
            <div class="menu">
                <h1>Game over</h1>

                <a href="/start-snake">Play Snake Game again</a>
                <a href="/start-dodge">Play Dodge Game</a>
                <a href="/snake-results">See Snake Game results (JSON)</a>
                <a href="/dodge-results">See Dodge Game results (JSON)</a>
                <a href="/see-snake-results-csv">See Snake Game results(CSV)</a>
                <a href="/see-dodge-results-csv">See Dodge Game results(CSV)</a>
                <form action="/snake-results-username" method="get">
                    <p>See snake results (JSON) for a specific username:</p>
                    <input type="text" name="username" placeholder="username">
                    <button type="submit">Search</button>  
                </form>
            </div>
        </body>
        </html>
    '''
#name este parametrul trimis catre ruta din action a formularului -> snake-results-username, input ul din username devine valoarea username ul din ruta

#start dodge game and Game_over page with HTML for dodge_game
@app.get("/start-dodge", response_class=HTMLResponse)
def start_dodge_and_game_over_page():
    subprocess.run(["python", "dodge_game.py"])

    #alte butoane
    return '''  
            <!DOCTYPE html>
        <html>
        <head>
            <title>Game Over</title>
            <style>
                body {
                    font-family: Arial, sans-serif;
                    display: flex;
                    justify-content: center;
                    padding: 2rem;
                    align-items: center;
                    height: 100vh;
                }

                .menu {
                    background: white;
                    padding: 2rem;
                    border-radius: 10px;
                    text-align: center;
                    box-shadow: 0 2px 8px rgba(0,0,0,.15);
                }

                h1 {
                    margin-bottom: 1.5rem;
                }

                a {
                    display: block;
                    margin: 1rem;
                    padding: 1rem;
                    background: #1976d2;
                    color: white;
                    text-decoration: none;
                    border-radius: 6px;
                }

                a:hover {
                    background: #125aa0;
                }
            </style>
        </head>
        <body>
            <div class="menu">
                <h1>Game over</h1>

                <a href="/start-dodge">Play Dodge Game again</a>
                <a href="/start-snake">Play Snake Game</a>
                <a href="/dodge-results">See Dodge Game results (JSON)</a>
                <a href="/snake-results">See Snake Game results (JSON)</a>
                <a href="/see-snake-results-csv">See Snake Game results(CSV)</a>
                <a href="/see-dodge-results-csv">See Dodge Game results(CSV)</a>
                <form action="/dodge-results-username" method="get">
                    <p>See dodge results (JSON) for a specific username:</p>
                    <input type="text" name="username" placeholder="username">
                    <button type="submit">Search</button>  
                </form>
            </div>
        </body>
        </html>
    '''

#---------------------------------------------------------------------------------------------------------------------------------------------------------
#RESULTS

@app.get("/see-snake-results-csv")
def csv_endpoint(db: Session = Depends(get_db)):
    results =  db.query(GameResultSnake).all()
    #JSON
    final = []
    for result in results:
        final.append({
                "id": result.id,
                "game_name": result.game_name,
                "username": result.user,
                "food_eaten": result.food_eaten,
                "powerups_eaten": result.powerups_eaten,
                "won": result.won,
                "score": result.score,
                "duration_seconds": result.duration_seconds,
                "date_played": result.date_played,
            })
    final_sorted = sorted(final, key = lambda x: x["score"], reverse=True)
        
    #total stats by username
    total_stats_username = {}
    for result in results:
        username = result.user
        if username not in total_stats_username:
            total_stats_username[username] = {
                    "total_games_played": 0,
                    "total_games_won": 0,
                    "total_food_eaten": 0,
                    "total_powerups_eaten": 0,
                    "total_time_played": 0,
                    "total_score": 0
            }

        total_stats_username[username]["total_score"] += result.score
        total_stats_username[username]["total_games_played"] += 1
        total_stats_username[username]["total_food_eaten"] += result.food_eaten
        total_stats_username[username]["total_powerups_eaten"] += result.powerups_eaten
        total_stats_username[username]["total_time_played"] += result.duration_seconds
        #verificam daca a castigat, +1 petru game won
        if result.won == 1:
                        total_stats_username[username]["total_games_won"] =+ 1

    #Din JSON in CSV
    csv_content = "Leaderboard sorted desc by score"
    csv_content = "id,game_name,username,food_eaten,powerups_eaten,won,score,duration_seconds,date_played\n"

    for result in final_sorted:
         csv_content += f'{result["id"]},{result["game_name"]},{result["username"]},{result["food_eaten"]},{result["powerups_eaten"]}{result["won"]},{result["score"]},{result["duration_seconds"]},{result["date_played"]}\n'

    csv_content += "\n"
    csv_content = "Total stats by username"

    csv_content="username,total_games_played,total_games_won,total_food_eaten,total_powerups_eaten,total_time_played,total_score\n"
    for username, stats in total_stats_username.items():
         csv_content += f'{username},{stats["total_games_played"]},{stats["total_games_won"]},{stats["total_food_eaten"]},{stats["total_powerups_eaten"]},{stats["total_time_played"]},{stats["total_score"]}\n'
        
    #RETURN
    return Response(content=csv_content, media_type="text/csv")
    

@app.get("/see-dodge-results-csv")
def csv_endpoint(db: Session = Depends(get_db)):
    results = db.query(GameResultDodge).all()
    final = []
    for result in results:
        final.append({
                "id": result.id,
                "game_name": result.game_name,
                "username": result.user,
                "won": result.won,
                "score": result.score,
                "powerups_unlocked": result.powerups_unlocked,
                "duration_seconds": result.duration_seconds,
                "date_played": result.date_played,
            })
    final_sorted = sorted(final, key = lambda x: x["score"], reverse=True)
        
    #total stats by username
    total_stats_username = {}
    for result in results:
        username = result.user
        if username not in total_stats_username:
            total_stats_username[username] = {
                    "total_games_played": 0,
                    "total_games_won": 0,
                    "total_powerups_unlocked": 0,
                    "total_time_played": 0,
                    "total_score": 0
            }
        
        total_stats_username[username]["total_score"] += result.score
        total_stats_username[username]["total_games_played"] += 1
        total_stats_username[username]["total_powerups_unlocked"] += int(result.powerups_unlocked)
        total_stats_username[username]["total_time_played"] += int(result.duration_seconds)
        #verificam daca a castigat, +1 petru game won
        if result.won == 1:
                        total_stats_username[username]["total_games_won"] =+ 1

    #Din JSON in CSV
    csv_content = "Leaderboard sorted desc by score"
    csv_content = "id,game_name,username,won,score,powerups_unlocked,duration_seconds,date_played\n"

    for result in final_sorted:
         csv_content += f'{result["id"]},{result["game_name"]},{result["username"]},{result["won"]},{result["score"]}{result["powerups_unlocked"]},{result["duration_seconds"]},{result["date_played"]}\n'

    csv_content += "\n"
    csv_content = "Total stats by username"

    csv_content="username,total_games_played,total_games_won,total_food_eaten,total_powerups_eaten,total_time_played,total_score\n"
    for username, stats in total_stats_username.items():
         csv_content += f'{username},{stats["total_games_played"]},{stats["total_games_won"]},{stats["total_powerups_unlocked"]},{stats["total_time_played"]},{stats["total_score"]}\n'
        
    #RETURN
    return Response(content=csv_content, media_type="text/csv")


@app.get("/snake-results")
def snake_results(db: Session = Depends(get_db)):
    results =  db.query(GameResultSnake).all()
    #JSON
    final = []
    for result in results:
        final.append({
                "id": result.id,
                "game_name": result.game_name,
                "username": result.user,
                "food_eaten": result.food_eaten,
                "powerups_eaten": result.powerups_eaten,
                "won": result.won,
                "score": result.score,
                "duration_seconds": result.duration_seconds,
                "date_played": result.date_played,
            })
    final_sorted = sorted(final, key = lambda x: x["score"], reverse=True)
        
    #total stats by username
    total_stats_username = {}
    for result in results:
        username = result.user
        if username not in total_stats_username:
            total_stats_username[username] = {
                    "total_games_played": 0,
                    "total_games_won": 0,
                    "total_food_eaten": 0,
                    "total_powerups_eaten": 0,
                    "total_time_played": 0,
                    "total_score": 0
            }

        total_stats_username[username]["total_score"] += result.score
        total_stats_username[username]["total_games_played"] += 1
        total_stats_username[username]["total_food_eaten"] += result.food_eaten
        total_stats_username[username]["total_powerups_eaten"] += result.powerups_eaten
        total_stats_username[username]["total_time_played"] += result.duration_seconds
        #verificam daca a castigat, +1 petru game won
        if result.won == 1:
                        total_stats_username[username]["total_games_won"] =+ 1

    #RETURN
    return ({
         "LEADERBOARD SORTED DESC. BY SCORE": final_sorted,
         "TOTAL STATS BY USERNAME": total_stats_username
    })


@app.get("/dodge-results")
def dodge_results(db: Session = Depends(get_db)):
    results = db.query(GameResultDodge).all()
    final = []
    for result in results:
        final.append({
                "id": result.id,
                "game_name": result.game_name,
                "username": result.user,
                "won": result.won,
                "score": result.score,
                "powerups_unlocked": result.powerups_unlocked,
                "duration_seconds": result.duration_seconds,
                "date_played": result.date_played,
            })
    final_sorted = sorted(final, key = lambda x: x["score"], reverse=True)
        
    #total stats by username
    total_stats_username = {}
    for result in results:
        username = result.user
        if username not in total_stats_username:
            total_stats_username[username] = {
                    "total_games_played": 0,
                    "total_games_won": 0,
                    "total_powerups_unlocked": 0,
                    "total_time_played": 0,
                    "total_score": 0
            }
        
        total_stats_username[username]["total_score"] += result.score
        total_stats_username[username]["total_games_played"] += 1
        total_stats_username[username]["total_powerups_unlocked"] += int(result.powerups_unlocked)
        total_stats_username[username]["total_time_played"] += int(result.duration_seconds)
        #verificam daca a castigat, +1 petru game won
        if result.won == 1:
                        total_stats_username[username]["total_games_won"] =+ 1

    #RETURN
    return ({
         "LEADERBOAD SORTED DESC. BY SCORE": final_sorted,
         "TOTAL STATS BY USERNAME": total_stats_username
    })

@app.get("/snake-results-username")
def snake_results_user(username, db:Session = Depends(get_db)):
    results = db.query(GameResultSnake).where(GameResultSnake.user == username).all()
    final = []
    for result in results:
        final.append({
                "id": result.id,
                "game_name": result.game_name,
                "username": result.user,
                "won": result.won,
                "score": result.score,
                "food_eaten": result.food_eaten,
                "powerups_eaten": result.powerups_eaten,
                "duration_seconds": result.duration_seconds,
                "date_played": result.date_played,
            })
    return final


@app.get("/dodge-results-username")
def dodge_results_user(username, db:Session = Depends(get_db)):
    results = db.query(GameResultDodge).where(GameResultDodge.user == username).all()
    final = []
    for result in results:
        final.append({
                "id": result.id,
                "game_name": result.game_name,
                "username": result.user,
                "won": result.won,
                "score": result.score,
                "powerups_unlocked": result.powerups_unlocked,
                "duration_seconds": result.duration_seconds,
                "date_played": result.date_played,
            })
    return final
