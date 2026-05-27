from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    db_name: str
    db_user: str
    db_password: str
    db_port: int
    db_host: str

    #Alembic
    db_host_alembic: str

    debug: bool = False

    @property
    def database_url(self):
        return f'postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}'
    
    @property
    def alembic_url(self):
        return f'postgresql+asyncpg://{self.db_user}:{self.db_password}@{self.db_host_alembic}:{self.db_port}/{self.db_name}'

    model_config = {
        'env_file': '.env',
        'extra': 'ignore',
    }

settings = Settings() #type: ignore