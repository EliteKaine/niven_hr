from discord.ext import commands
from discord import app_commands

class Writes(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="merits", description="Post your merits for our log")
    async def merits_post(self, ctx, merits: int, system: str, method: str):
        print(f"Merits received: {merits} merits from {system} by {method}, posted by {ctx.user.nick}")
        response = await self.bot.db.users.find_one({"user": ctx.user.nick}, {"_id": 1})
        if not response:
            print(await self.bot.db.users.insert_one({
                "_id": ctx.user.nick,
                "allegiance": "Nakato Kaine",
                "lastActivity": ctx.created_at,
                "joinedAt": ctx.user.joined_at,
                "rank": "Pledge"
            }))
        feedback = await self.bot.db.contributions.insert_one({
            "userName": ctx.user.nick,
            "systemName": system,
            "merits": merits,
            "method": method,
            "contributedAt": ctx.created_at
        })
        ctx.response.send_message("Merits received. Nakato Kaine thanks you!")



async def setup(bot: commands.Bot):
    await bot.add_cog(Writes(bot))