from discord.ext import commands
from discord import app_commands
from db_types import User
import logging

class Writes(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    async def in_db(self, user: User) -> bool:
        response = self.bot.db["users"].find_one({"user": user["name"]})
        if not response:
            print(await self.bot.db["users"].insert_one(user))


    @app_commands.command(name="merits", description="Post your merits for our log")
    async def merits_post(self, ctx, merits: int, system: str, method: str):
        print(f"Merits received: {merits} merits from {system} by {method}, posted by {ctx.user.nick}")
        submitter: User = {
            "name": ctx.user.nick,
            "allegiance": "Nakato Kaine",
            "affiliations": [],
            "joinedAt": ctx.user.joinedAt
        }
        await self.in_db(submitter) # check that the user is in the DB. If not, insert it


        feedback = await self.bot.db["contributions"].insert_one({
            "userName": ctx.user.nick,
            "systemName": system,
            "merits": merits,
            "method": method,
            "contributedAt": ctx.created_at
        })
        ctx.response.send_message("Merits received. Nakato Kaine thanks you!")



async def setup(bot: commands.Bot):
    await bot.add_cog(Writes(bot))