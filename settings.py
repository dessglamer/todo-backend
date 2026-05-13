from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    data_folder: str = 'E:\Work\FW\Python\TODO\todo-backend'


settings = Settings()
