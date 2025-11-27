from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from database.connection import Base

# ============= МОДЕЛЬ 1: ОПЕРАТОР =============
class Operator(Base):
    __tablename__ = "operators"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    is_active = Column(Boolean, default=True, index=True)
    max_load = Column(Integer, default=10)  # максимум активных контактов
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    contacts = relationship("Contact", back_populates="operator")
    source_configs = relationship("OperatorSourceConfig", back_populates="operator")
    
    def current_load(self) -> int:
        """Текущая нагрузка: количество активных контактов"""
        return len([c for c in self.contacts if c.status == "active"])
    
    def can_accept_load(self) -> bool:
        """Может ли оператор принять новое обращение?"""
        return self.is_active and self.current_load() < self.max_load

# ============= МОДЕЛЬ 2: ИСТОЧНИК (БОТ) =============
class Source(Base):
    __tablename__ = "sources"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    contacts = relationship("Contact", back_populates="source")
    operator_configs = relationship("OperatorSourceConfig", back_populates="source")

# ============= МОДЕЛЬ 3: КОНФИГУРАЦИЯ ОПЕРАТОРА ПО ИСТОЧНИКУ =============
class OperatorSourceConfig(Base):
    __tablename__ = "operator_source_config"
    
    id = Column(Integer, primary_key=True, index=True)
    operator_id = Column(Integer, ForeignKey("operators.id"), index=True)
    source_id = Column(Integer, ForeignKey("sources.id"), index=True)
    weight = Column(Float, default=1.0)  # Вес (компетенция) оператора по источнику
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    operator = relationship("Operator", back_populates="source_configs")
    source = relationship("Source", back_populates="operator_configs")

# ============= МОДЕЛЬ 4: ЛИД (КЛИЕНТ) =============
class Lid(Base):
    __tablename__ = "lids"
    
    id = Column(Integer, primary_key=True, index=True)
    external_id = Column(String, unique=True, index=True)  # Уникальный внешний ID
    email = Column(String, nullable=True, index=True)
    phone = Column(String, nullable=True, index=True)
    name = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    contacts = relationship("Contact", back_populates="lid")

# ============= МОДЕЛЬ 5: ОБРАЩЕНИЕ (КОНТАКТ) =============
class Contact(Base):
    __tablename__ = "contacts"
    
    id = Column(Integer, primary_key=True, index=True)
    lid_id = Column(Integer, ForeignKey("lids.id"), nullable=False)
    source_id = Column(Integer, ForeignKey("sources.id"), nullable=False)
    operator_id = Column(Integer, ForeignKey("operators.id"), nullable=True)  # может быть NULL
    status = Column(String, default="pending")  # pending, active, closed
    message = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    closed_at = Column(DateTime, nullable=True)
    
    # Relationships
    lid = relationship("Lid", back_populates="contacts")
    source = relationship("Source", back_populates="contacts")
    operator = relationship("Operator", back_populates="contacts")