# Инструкция по загрузке проекта на GitHub

## Шаг 1: Подготовка проекта

Убедитесь, что все файлы проекта находятся в директории `crm_leads_distribution/` и структура корректна:

```
crm_leads_distribution/
├── main.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── GITHUB_DEPLOYMENT.md
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── models.py
├── schemas/
│   ├── __init__.py
│   ├── operator.py
│   ├── lid.py
│   ├── source.py
│   └── contact.py
├── services/
│   ├── __init__.py
│   ├── operator_service.py
│   ├── lid_service.py
│   ├── source_service.py
│   ├── contact_service.py
│   └── distribution.py
├── api/
│   ├── __init__.py
│   ├── operator_routes.py
│   ├── source_routes.py
│   ├── contact_routes.py
│   └── stats_routes.py
└── tests/
    ├── __init__.py
    └── test_distribution.py
```

## Шаг 2: Инициализация Git репозитория

```bash
# Перейти в директорию проекта
cd crm_leads_distribution

# Инициализировать Git репозиторий
git init

# Добавить все файлы в staging area
git add .

# Сделать первый коммит
git commit -m "Initial commit: CRM Leads Distribution Service"
```

## Шаг 3: Создание репозитория на GitHub

1. **Зайдите на GitHub.com** и войдите в свой аккаунт
2. **Нажмите "+"** в правом верхнем углу → "New repository"
3. **Заполните информацию:**
   - Repository name: `crm-leads-distribution` (или другое название)
   - Description: `Mini-CRM сервис для автоматического распределения лидов между операторами`
   - Public/Private: выберите нужный вариант
   - **НЕ добавляйте README.md, .gitignore или license** - мы уже создали их локально

## Шаг 4: Привязка локального репозитория к GitHub

```bash
# Добавить удалённый репозиторий (замените YOUR_USERNAME на ваш GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/crm-leads-distribution.git

# Отправить код на GitHub
git push -u origin main
```

Если команда `git push` не работает, попробуйте:
```bash
git push -u origin master
```

## Шаг 5: Проверка загрузки

1. **Обновите страницу репозитория** на GitHub
2. **Убедитесь**, что все файлы загружены корректно
3. **Проверьте README.md** - он должен отображаться на главной странице репозитория

## Шаг 6: Дополнительные настройки (опционально)

### Добавить описание проекта
В настройках репозитория можно добавить:
- Topics: `python`, `fastapi`, `crm`, `leads`, `distribution`
- Website: `http://localhost:8000` (для локального запуска)
- Description: полное описание проекта

### Настроить ветки
```bash
# Создать ветку для разработки
git checkout -b develop

# Установить основную ветку (если нужно)
git branch -M main
```

## Шаг 7: Клонирование репозитория (для других разработчиков)

```bash
# Клонировать репозиторий
git clone https://github.com/YOUR_USERNAME/crm-leads-distribution.git

# Перейти в директорию проекта
cd crm-leads-distribution

# Создать виртуальное окружение
python -m venv venv

# Активировать виртуальное окружение
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows

# Установить зависимости
pip install -r requirements.txt

# Запустить приложение
uvicorn main:app --reload
```

## Полезные команды Git

```bash
# Проверить статус
git status

# Просмотреть историю коммитов
git log --oneline

# Добавить конкретный файл
git add filename.py

# Сделать коммит с сообщением
git commit -m "Описание изменений"

# Отправить изменения на GitHub
git push

# Получить обновления с GitHub
git pull
```

## Решение возможных проблем

### Ошибка: "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/crm-leads-distribution.git
```

### Ошибка: "failed to push some refs"
```bash
git pull --rebase origin main
git push -u origin main
```

### Ошибка: "permission denied"
- Проверьте правильность URL репозитория
- Убедитесь, что у вас есть права на запись в репозиторий
- Используйте SSH если нужно: `git@github.com:USERNAME/REPOSITORY.git`

## Дополнительные рекомендации

1. **Регулярно делайте коммиты** с понятными сообщениями
2. **Используйте ветки** для новых функций
3. **Добавьте CI/CD** (GitHub Actions) для автоматического тестирования
4. **Настройте Issues и Projects** для управления задачами
5. **Добавьте лицензию** если планируете открытый исходный код

---

**Ваш проект теперь на GitHub!** 🎉

Ссылка на репозиторий: `https://github.com/YOUR_USERNAME/crm-leads-distribution`