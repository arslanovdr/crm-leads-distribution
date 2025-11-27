from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.connection import init_db
from api.operator_routes import router as operator_router
from api.source_routes import router as source_router
from api.contact_routes import router as contact_router
from api.stats_routes import router as stats_router

# Инициализировать БД при запуске
init_db()

# Создать FastAPI приложение
app = FastAPI(
    title="CRM Leads Distribution API",
    description="Сервис распределения лидов между операторами",
    version="1.0.0"
)

# Добавить CORS middleware (для production нужна конфигурация)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключить маршруты
app.include_router(operator_router)
app.include_router(source_router)
app.include_router(contact_router)
app.include_router(stats_router)

@app.get("/")
def root():
    """Health check"""
    return {"status": "ok", "message": "CRM Leads Distribution Service is running"}

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)