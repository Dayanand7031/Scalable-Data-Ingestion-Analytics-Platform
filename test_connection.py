from app.db.session import engine

try:
    with engine.connect():
        print("Connected Successfully!")
except Exception as e:
    print(e)