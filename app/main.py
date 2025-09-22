from fastapi import FastAPI
from .database import Base, engine
from .routers import auth, projects, tasks

# Cria tabelas
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Portfólio API", version="1.0.0")

# Inclui routers
app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(tasks.router)

@app.get("/")
def root():
    return {"message": "Bem-vindo à API de Portfólio! Veja /docs"}
