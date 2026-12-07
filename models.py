from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship

from database import Base

class Teams(Base):
	__tablename__ = "teams"
	
	id = Column(Integer, primary_key=True, autoincrement=True)
	name = Column(String(100), nullable=False)
	game = Column(String(100), nullable=False)
	generation = Column(Integer, nullable=False)
	region = Column(String(100), nullable=False)

	pokemon = relationship("Pokemon", back_populates="team", viewonly=True)

class Pokemon(Base):
	__tablename__ = "pokemon"

	id = Column(Integer, primary_key=True, index=True)
	team_id = Column(Integer, ForeignKey("teams.id", ondelete="CASCADE"), nullable=False)

	species = Column(String(100), nullable=False)
	generation = Column(Integer, nullable=False)
	nickname = Column(String(100))

	type1 = Column(String(30), nullable=False)
	type2 = Column(String(30))

	ability = Column(String(100))
	held_item = Column(String(100))
	nature = Column(String(50))

	move1 = Column(String(100))
	move2 = Column(String(100))
	move3 = Column(String(100))
	move4 = Column(String(100))

	sprite = Column(Text)
	sprite_HD = Column(Text)

	team = relationship(
		"Teams",
		back_populates="pokemon",
		viewonly=True
	)