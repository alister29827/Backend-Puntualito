# app/models.py

# 1. Todas las importaciones al principio del archivo
import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

# 2. Se define la Base ANTES de que cualquier clase la use
Base = declarative_base()

# 3. Se definen los modelos (clases)
class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    code = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    full_name = Column(String, nullable=False)
    
    # Relación: Un usuario puede tener muchas asistencias
    attendances = relationship('Attendance', back_populates='user')
    # Relación: Un usuario puede tener muchos ajustes
    adjustments = relationship('Adjustment', back_populates='user')


class Attendance(Base):
    __tablename__ = 'attendances'
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)  # <-- sin paréntesis
    type = Column(String, nullable=False)  # 'entrada' o 'salida'
    note = Column(String, nullable=True)
    user = relationship('User', back_populates='attendances')


class Adjustment(Base):
    __tablename__ = 'adjustments'
    
    id = Column(Integer, primary_key=True, index=True)
    fecha = Column(String, nullable=False)  # Formato: YYYY-MM-DD
    minutos = Column(Integer, nullable=False)
    motivo = Column(String, nullable=True)
    
    # Clave foránea que apunta a la tabla 'users'
    user_id = Column(Integer, ForeignKey('users.id'))

    # Relación: Un ajuste pertenece a un solo usuario
    user = relationship('User', back_populates='adjustments')