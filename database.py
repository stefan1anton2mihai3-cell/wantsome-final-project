
from sqlalchemy import create_engine
from sqlalchemy.orm import(sessionmaker)

#cream engine 
engine = create_engine('sqlite:///game_raw_stats.db', echo=False)
SessionFactory = sessionmaker(bind=engine)
print('Engine ready.')


#testam conectivitatea
with engine.connect() as conn:
    result = conn.execute(__import__('sqlalchemy').text('SELECT sqlite_version()'))
    print(f'SQLite version: {result.scalar()}')