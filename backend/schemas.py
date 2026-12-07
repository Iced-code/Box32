from pydantic import BaseModel, ConfigDict


class PokemonResponse(BaseModel):
    id: int
    team_id: int

    species: str
    generation: int
    nickname: str | None = None

    type1: str
    type2: str | None = None

    ability: str | None = None
    held_item: str | None = None
    nature: str | None = None

    move1: str | None = None
    move2: str | None = None
    move3: str | None = None
    move4: str | None = None

    sprite: str | None = None
    sprite_HD: str | None = None

    model_config = ConfigDict(from_attributes=True)

class TeamsResponse(BaseModel):
    id: int
    name: str
    game: str
    generation: int
    region: str

    pokemon: list[PokemonResponse] = []

    model_config = ConfigDict(from_attributes=True)