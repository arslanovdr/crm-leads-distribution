from sqlalchemy.orm import Session
from database.models import Contact, Operator, Source, OperatorSourceConfig
from typing import Optional, List, Tuple
from sqlalchemy import func

class DistributionService:
    """
    Сервис для интеллектуального распределения обращений между операторами.
    
    Использует детерминированный алгоритм балансировки нагрузки:
    - Вычисляет идеальное распределение по весам
    - Отслеживает текущее распределение
    - Выбирает оператора, наиболее отстающего от своей доли
    """
    
    @staticmethod
    def get_available_operators_for_source(db: Session, source_id: int) -> List[Tuple[Operator, float]]:
        """
        Получить список доступных операторов для источника (активные и не перегруженные).
        
        Возвращает список кортежей (Operator, weight)
        """
        # Получить конфигурацию операторов для источника
        configs = db.query(OperatorSourceConfig).filter(
            OperatorSourceConfig.source_id == source_id
        ).all()
        
        available = []
        for config in configs:
            operator = db.query(Operator).filter(Operator.id == config.operator_id).first()
            if operator and operator.can_accept_load():
                available.append((operator, config.weight))
        
        return available
    
    @staticmethod
    def calculate_weight_distribution(weighted_operators: List[Tuple[Operator, float]]) -> dict:
        """
        Вычислить процентное распределение нагрузки по весам.
        
        Пример: 
        Input: [(Operator1, 10), (Operator2, 30)]
        Output: {Operator1.id: 0.25, Operator2.id: 0.75}
        """
        total_weight = sum(weight for _, weight in weighted_operators)
        
        if total_weight == 0:
            return {}
        
        distribution = {}
        for operator, weight in weighted_operators:
            distribution[operator.id] = weight / total_weight
        
        return distribution
    
    @staticmethod
    def get_operator_contact_count_for_source(db: Session, operator_id: int, source_id: int) -> int:
        """
        Получить количество активных контактов оператора для конкретного источника.
        
        Используется для более точного расчёта распределения по источнику.
        """
        count = db.query(Contact).filter(
            Contact.operator_id == operator_id,
            Contact.source_id == source_id,
            Contact.status == "active"
        ).count()
        return count
    
    @staticmethod
    def calculate_distribution_deficit(
        db: Session,
        weighted_operators: List[Tuple[Operator, float]],
        source_id: int
    ) -> dict:
        """
        Вычислить для каждого оператора его "недоимку" (deficit).
        
        Deficit = идеальная_доля - текущая_доля
        
        Положительный deficit означает, что оператор отстаёт и должен получить контакт.
        Отрицательный deficit означает переизбыток нагрузки.
        """
        ideal_distribution = DistributionService.calculate_weight_distribution(weighted_operators)
        total_contacts = db.query(Contact).filter(
            Contact.source_id == source_id,
            Contact.status == "active"
        ).count()
        
        deficit = {}
        for operator, _ in weighted_operators:
            ideal_share = ideal_distribution.get(operator.id, 0)
            current_count = DistributionService.get_operator_contact_count_for_source(
                db, operator.id, source_id
            )
            
            # Вычисляем идеальное количество контактов на этого оператора
            # если бы было total_contacts + 1 контактов
            ideal_count = ideal_share * (total_contacts + 1)
            
            # Дефицит = насколько контактов не хватает
            deficit[operator.id] = ideal_count - current_count
        
        return deficit
    
    @staticmethod
    def select_operator(db: Session, source_id: int) -> Optional[int]:
        """
        ⭐ ГЛАВНЫЙ МЕТОД: Выбрать оптимального оператора для контакта из источника.
        
        Алгоритм:
        1. Получить доступных операторов (активные, не перегруженные)
        2. Если нет → вернуть None
        3. Если один → вернуть его ID
        4. Если несколько → выбрать с максимальным дефицитом (наиболее "отстающего")
        
        Returns:
            int - ID оператора
            None - если нет подходящих операторов
        """
        available_operators = DistributionService.get_available_operators_for_source(db, source_id)
        
        # Нет доступных операторов
        if not available_operators:
            return None
        
        # Один оператор — выбираем его
        if len(available_operators) == 1:
            return available_operators[0][0].id
        
        # Несколько операторов — используем балансировку по дефициту
        deficit_scores = DistributionService.calculate_distribution_deficit(
            db, available_operators, source_id
        )
        
        # Выбираем оператора с максимальным дефицитом
        selected_operator_id = max(deficit_scores.items(), key=lambda x: x[1])[0]
        
        return selected_operator_id
    
    @staticmethod
    def distribute_contact(db: Session, source_id: int) -> Optional[int]:
        """
        Публичный метод для распределения обращения.
        Обёртка над select_operator с дополнительной логикой.
        
        Returns:
            int - ID выбранного оператора
            None - если нет подходящих операторов
        """
        return DistributionService.select_operator(db, source_id)