import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.connection import Base
from database.models import Operator, Source, OperatorSourceConfig, Contact, Lid
from services.distribution import DistributionService
from services.operator_service import OperatorService
from services.source_service import SourceService
from services.lid_service import LidService

# Используем in-memory SQLite для тестов
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

@pytest.fixture
def test_db():
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
    Base.metadata.create_all(bind=engine)
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    db = TestingSessionLocal()
    yield db
    db.close()

def test_select_single_operator(test_db):
    """Тест: выбор единственного доступного оператора"""
    # Создать оператора
    op = Operator(name="Op1", is_active=True, max_load=10)
    test_db.add(op)
    test_db.commit()
    
    # Создать источник
    source = Source(name="source1")
    test_db.add(source)
    test_db.commit()
    
    # Добавить оператора к источнику
    config = OperatorSourceConfig(operator_id=op.id, source_id=source.id, weight=1.0)
    test_db.add(config)
    test_db.commit()
    
    # Выбрать оператора
    selected = DistributionService.select_operator(test_db, source.id)
    assert selected == op.id

def test_weight_distribution_calculation(test_db):
    """Тест: расчёт процентного распределения весов"""
    op1 = Operator(name="Op1", is_active=True, max_load=10)
    op2 = Operator(name="Op2", is_active=True, max_load=10)
    test_db.add_all([op1, op2])
    test_db.commit()
    
    weighted = [(op1, 10), (op2, 30)]
    distribution = DistributionService.calculate_weight_distribution(weighted)
    
    assert distribution[op1.id] == pytest.approx(0.25, 0.01)
    assert distribution[op2.id] == pytest.approx(0.75, 0.01)

def test_no_available_operators(test_db):
    """Тест: нет доступных операторов (все перегружены)"""
    op = Operator(name="Op1", is_active=False, max_load=10)
    test_db.add(op)
    test_db.commit()
    
    source = Source(name="source1")
    test_db.add(source)
    test_db.commit()
    
    config = OperatorSourceConfig(operator_id=op.id, source_id=source.id, weight=1.0)
    test_db.add(config)
    test_db.commit()
    
    selected = DistributionService.select_operator(test_db, source.id)
    assert selected is None

def test_operator_with_max_deficit_selected(test_db):
    """Тест: выбирается оператор с максимальным дефицитом"""
    # Создать операторов
    op1 = Operator(name="Op1", is_active=True, max_load=10)
    op2 = Operator(name="Op2", is_active=True, max_load=10)
    test_db.add_all([op1, op2])
    test_db.commit()
    
    # Создать источник
    source = Source(name="source1")
    test_db.add(source)
    test_db.commit()
    
    # Добавить операторов к источнику с разными весами
    config1 = OperatorSourceConfig(operator_id=op1.id, source_id=source.id, weight=10)
    config2 = OperatorSourceConfig(operator_id=op2.id, source_id=source.id, weight=30)
    test_db.add_all([config1, config2])
    test_db.commit()
    
    # Создать несколько контактов для Op1 (чтобы создать дефицит у Op2)
    lid = Lid(external_id="test_lid")
    test_db.add(lid)
    test_db.commit()
    
    contact1 = Contact(lid_id=lid.id, source_id=source.id, operator_id=op1.id, status="active")
    contact2 = Contact(lid_id=lid.id, source_id=source.id, operator_id=op1.id, status="active")
    test_db.add_all([contact1, contact2])
    test_db.commit()
    
    # Выбрать оператора - должен выбрать Op2 (больший дефицит)
    selected = DistributionService.select_operator(test_db, source.id)
    assert selected == op2.id