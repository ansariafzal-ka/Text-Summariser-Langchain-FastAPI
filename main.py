from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware
from src.routes.documents_routes import router as documents_router
from src.config.db import Base, engine

Base.metadata.create_all(engine)

app = FastAPI(title='Text Summariser')
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*'],
    allow_credentials=True
)

app.include_router(documents_router)

@app.get('/health', status_code=status.HTTP_200_OK)
def health_check():
    return {'status': status.HTTP_200_OK}
