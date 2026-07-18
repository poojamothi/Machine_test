from fastapi import FastAPI, Form
from sqlalchemy import create_engine, text
from fastapi.responses import HTMLResponse
DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

app = FastAPI()

@app.on_event("startup")
def startup():
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT
            )
        """))
        conn.commit()




@app.get("/", response_class =HTMLResponse)
def home():
    return """
    <form actions ="/contact" method="post">
        Name: <input type="text" name="name"><br>
        email:<input type="email" name="email><br>
        message:<textarea name ="message"></textarea><br>
        <input type="submit" value="submit">
    </form>
    """


@app.post("/contact")
def submit_cont(name:str = Form(...) ,
                 email: str = Form(...),
                 message :str = Form(...)):
    with engine.connect() as conn:
        conn.execute(
            text("""
                 INSERT INTO contacts (name, email, message) VALUES (:name, :email, :message)
                 """),
            {
                "name": name,
                "email":email,
                "message":message
            }     

        )
        conn.commit()
    return {"message": "contact submitted"}

@app.get("/contacts")
def get_cont():
    with engine.connect() as conn:
        res =conn.execute(
            text("SELECT * FROM contacts"))
        contacts = [dict(row.mapping) for row in result]

    return contacts