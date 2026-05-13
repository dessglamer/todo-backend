import uvicorn
from resources import Entry, EntryManager
from pydantic_settings import BaseSettings
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "https://wexler.io"  # адрес на котором работает фронт-энд
]


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,    # Список разрешенных доменов
    allow_credentials=True,   # Разрешить Cookies и Headers
    allow_methods=["*"],      # Разрешить все HTTP методы
    allow_headers=["*"],      # Разрешить все хедеры
)

class Settings(BaseSettings):
    data_folder: str = 'E:\Work\FW\Python\TODO\todo-backend'

settings = Settings()


@app.get("/")
async def hello_world():
    return {"Hello": "World"}

@app.get("/api/entries")
async def get_entries() -> list:
    entry_manager = EntryManager(settings.data_folder)
    entry_manager.load()
    new_entries = []
    for entry in entry_manager.entries:
        new_entries.append(entry.json())
    """
    Получить записи
    :return
    """
    return new_entries

@app.post("/api/save_entries/")
async def save_entries(data: list[dict]) -> list:
    entry_manager = EntryManager(settings.data_folder)
    for entries in data:
        entry = Entry.from_json(entries)
        entry_manager.entries.append(entry)
    return {'status': 'success'}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)