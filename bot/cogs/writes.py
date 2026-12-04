from discord.ext import commands
from discord import app_commands
from db_types import User
import logging

class Writes(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    async def in_db(self, user: User) -> None:
        response = self.bot.db["users"].find_one({"user": user["name"]})
        if not response:
            print(await self.bot.db["users"].insert_one(user))

    async def sys_upload(self, system: str) -> None:
        response = self.bot.db["systems"].find_one({"systemName": system})
        if not response:
            print(await self.bot.db["systems"].insert_one({
                "_id": system
            }))


    @app_commands.command(name="merits", description="Post your merits for our log")
    async def merits_post(self, ctx, merits: int, system: str, method: str):
        print(f"Merits received: {merits} merits from {system} by {method}, posted by {ctx.user.nick}")
        submitter: User = {
            "name": ctx.user.nick,
            "allegiance": "Nakato Kaine",
            "affiliations": [],
            "joinedAt": ctx.user.joined_at
        }
        await self.in_db(submitter) # check that the user is in the DB. If not, insert it
        await self.sys_upload(system) # check that the system exists in DB. If not, insert it


        feedback = await self.bot.db["contributions"].insert_one({
            "userName": ctx.user.nick,
            "systemName": system,
            "merits": merits,
            "method": method,
            "contributedAt": ctx.created_at
        })
        if not feedback:
            logging.critical("Database didn't acknowledge receipt of your contribution.")
            ctx.response.send_message("Database didn't acknowledge receipt. Ping Ockhamsstubble and link this message.")
        else:
            ctx.response.send_message("Merits received. Nakato Kaine thanks you!")



async def setup(bot: commands.Bot):
    await bot.add_cog(Writes(bot))