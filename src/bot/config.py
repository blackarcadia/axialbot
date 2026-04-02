import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass
class Settings:
    token: str
    prefix: str = "!"


def load_settings() -> Settings:
    load_dotenv()

    token = os.getenv("DISCORD_BOT_TOKEN")
    if not token:
        raise RuntimeError("Environment variable DISCORD_BOT_TOKEN is required.")

    prefix = os.getenv("DISCORD_BOT_PREFIX", "!")
    return Settings(token=token, prefix=prefix)
