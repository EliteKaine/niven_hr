"""
Author: CMDR Ockhamsstubble
File: main.py
Copyright (c) CMDR Ockhamsstubble 2026

This program is licensed under the GNU GPL v3 or any later version.
See LICENCE.md for the full licence.
"""

import os
import discord
from discord.ext import commands
from pymongo import AsyncMongoClient

class Niven(commands.Bot):
    def __init__(self, mongo_uri: str):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!", intents=intents)
        self.mongo = AsyncMongoClient(mongo_uri)
        self.db = self.mongo["elite_community"]

    async def setup_hook(self) -> None:
        # load cogs
        for filename in os.listdir("./bot/cogs"):
            if filename.endswith(".py") and not filename.startswith("_"):
                await self.load_extension(f"bot.cogs.{filename[:-3]}") # load cog w/ filename, slice off .py
        await self.tree.sync()

    async def on_ready(self):
        print(f"{self.user} is online.")

    async def close(self):
        await self.mongo.close()
        await super().close()
