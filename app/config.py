from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()

@dataclass
class BotConfig:
    token: str
    admin_ids: list[int]

@dataclass
class Config:
    bot: BotConfig

def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "")
    admin_ids_raw = os.getenv("ADMIN_IDS", "")

    admin_ids: list[int] = []
    if admin_ids_raw:
        for part in admin_ids_raw.split(","):
            part = part.strip()
            if part.isdigit():
                admin_ids.append(int(part))

    return Config(
        bot=BotConfig(
            token=token,
            admin_ids=admin_ids
        )
    )
