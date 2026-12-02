from discord.ext import commands
from discord import app_commands


class Utils(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="ping")
    async def ping(self, ctx):
        """Ping the bot. If it's alive, it'll respond."""
        await ctx.response.send_message("Pong!")

    @app_commands.command(name="echo")
    async def echo(self, ctx, args: str):
        await ctx.response.send_message(args)
async def setup(bot: commands.Bot):
    await bot.add_cog(Utils(bot))