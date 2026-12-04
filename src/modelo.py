"""Modelo ORM: describe la tabla como una CLASE de Python.

ORM = Object-Relational Mapping (mapeo objeto-relacional).
La idea: en vez de escribir SQL a mano, describo la tabla con una clase
y la librería (SQLAlchemy) traduce a SQL por mí.
    una clase    <->  una tabla
    un objeto    <->  una fila
    un atributo  <->  una columna
"""
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

# Base: la clase madre de la que heredan todos los modelos.
Base = declarative_base()


class IngresoCategoria(Base):
    # __tablename__ : el nombre que tendra la tabla en la base de datos.
    __tablename__ = "ingreso_categoria"

    # cada atributo = una columna de la tabla:
    id = Column(Integer, primary_key=True)   # llave primaria, autonumerica
    categoria = Column(String)               # nombre de la categoria
    valor = Column(Integer)                  # ingreso total de esa categoria
