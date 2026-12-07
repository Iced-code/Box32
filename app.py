from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from sqlalchemy.orm import Session

from database import get_db
from models import Teams, Pokemon
from schemas import TeamsResponse, PokemonResponse

app = FastAPI(title="Box 32", description="Ayaan's Pokemon Teams Database")

app.add_middleware(
    CORSMiddleware, 
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {"message": "Box 32: Ayaan's Pokemon Teams Database"}

@app.get("/teams", response_model=list[TeamsResponse])
def get_teams(db: Session = Depends(get_db)):
    # return db.query(Teams).all()
    return db.query(Teams).order_by(Teams.generation.asc())

@app.get("/pokemon", response_model=list[PokemonResponse])
def get_pokemon(db: Session = Depends(get_db)):
    return db.query(Pokemon).all()

@app.get("/pokemon/species/{species}", response_model=list[PokemonResponse])
def get_pokemon_species(species: str, db: Session = Depends(get_db)):
    return db.query(Pokemon).filter(Pokemon.species.ilike(f"{species}%")).all()

@app.get("/pokemon/teams/{species}", response_model=list[TeamsResponse])
def get_teams_pokemon_species(species: str, db: Session = Depends(get_db)):
    return db.query(Teams).join(Pokemon).filter(
        Pokemon.species.ilike(f"{species}%")
    ).distinct().all()