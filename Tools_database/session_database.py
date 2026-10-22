from sqlalchemy.orm import (
DeclarativeBase,
Mapped,
mapped_column,
sessionmaker,
)
from sqlalchemy import Integer,String,Float,select
from Tools_database.connection import engine

class Base(DeclarativeBase):
  pass

class Product(Base):
  __tablename__="products"

  product_id: Mapped[int] = mapped_column(
    Integer,
    primary_key=True
  )
  name: Mapped[int] = mapped_column(
    String,
    unique=True
  )
  price: Mapped[float] = mapped_column(
    Float
  )
  quantity: Mapped[int]= mapped_column(Integer)

Base.metadata.create_all(engine)

SessionLocal=sessionmaker(bind=engine)