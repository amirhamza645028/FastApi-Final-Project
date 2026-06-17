from pydantic import BaseSettings, Extra

class Settings(BaseSettings):
    PROJECT_NAME: str = "Innovative 🚀"
    PROJECT_VERSION: str = "1.0.0"

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_SERVER: str
    POSTGRES_PORT: str
    POSTGRES_DB: str

    SECRET_KEY: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 5
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 15
    JWT_ALGORITHM: str = "HS256"
    DB_MODE: str = "sqlite"

    EMAIL_PASSWORD: str
    SENDER_EMAIL: str
    EMAIL_PROVIDER: str = "gmail"
    
    @property
    def DATABASE_URL(self):
        if self.DB_MODE == 'sqlite':
            return "sqlite:///./db.sqlite3"
        else:
            return (
                f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
                f"@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
            )


    class Config:
        env_file = ".env"
        extra = Extra.forbid  # <-- ERROR if extra vars appear

settings = Settings()



    