"""
Author: CMDR Ockhamsstubble
File: main.py
Copyright (c) CMDR Ockhamsstubble 2026

This program is licensed under the GNU GPL v3 or any later version.
See LICENCE.md for the full licence.
"""

import asyncio
import logging
import os
import sys

import discord.utils
from dotenv import load_dotenv

from bot.bot import Niven


async def main() -> None:

    # environment vars
    load_dotenv()
    disc_token = os.getenv("DISCORD_TOKEN") # discord bot token, required for discord access
    # db_token = os.getenv("DATABASE_TOKEN") # db token, required to read/write from db

    if not disc_token:
        logging.critical("Critical failure: no discord token")
        sys.exit(1)

    """
    if not db_token:
        logging.critical("Critical failure: no database token")
        sys.exit(2)
    """

    discord.utils.setup_logging(level=logging.INFO) # set logging level

    async with Niven() as bot:
        await bot.start(disc_token)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Keyboard interrupt received, exiting...")
        sys.exit(0)
    except Exception as e:
        logging.critical(f"Critical failure: {e}")
        sys.exit(3)