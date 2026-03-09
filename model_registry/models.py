
from sqlalchemy import Column, String
from database import Base

class Model(Base):
    __tablename__ = "models"

    name = Column(String, primary_key=True, index=True)
    version = Column(String)
    image = Column(String)
    endpoint = Column(String)
