# from pydantic_settings import BaseSettings  
# from dotenv import load_dotenv
# import os
# load_dotenv()

# class Settings(BaseSettings): 
#     DATABASE_URL : str = os.getenv("DATABASE_URL")
#     SECRETE_KEY : str = os.getenv("SECRETE_KEY")
#     ALGORITHM : str = os.getenv("ALGORITHM")
#     ACCESS_TOKEN_EXPIRE_MINUTES : int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES"))


# settings = Settings()  


from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRETE_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8"
    )

settings = Settings() 