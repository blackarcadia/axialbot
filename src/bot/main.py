import logging

import discord
from discord.ext import commands

from bot.config import Settings, load_settings
from bot.logging_config import setup_logging
from bot.cogs.ping import Ping


def create_bot(settings: Settings) -> commands.Bot:
    setup_logging()

    intents = discord.Intents.default()
    intents.message_content = True

    bot = commands.Bot(command_prefix=settings.prefix, intents=intents)

    @bot.event
    async def on_ready():
        logging.getLogger(__name__).info("Logged in as %s (id=%s)", bot.user, bot.user.id)

    bot.add_cog(Ping(bot))
    return bot


def main() -> None:
    settings = load_settings()
    bot = create_bot(settings)
    bot.run(settings.token, log_handler=None)


if __name__ == "__main__":
    main()
