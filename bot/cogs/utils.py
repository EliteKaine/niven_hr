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

    @app_commands.command(name="help")
    async def help(self, ctx):
        await ctx.response.send_message("Hi! I'm Ainsley Niven, Alliance Counsellor for Reorte. I manage merit tracking"
                                        "for Nakato Kaine. I'm developed my CMDR Ockhamsstubble, and my code can"
                                        "be found at https://github.com/elitekaine/niven_hr")
        await ctx.response.send_message("Use /merits post and fill in the arguments for general usage. For advanced"
                                        "usage, ask CMDR Ockhamsstubble.")
    @app_commands.command(name="licence")
    async def licence(self, ctx):
        await ctx.response.send_message("This program is licensed under the GNU GPL v3 or any later version.\n"
                                        "It it provided in the hope that it will be useful, but without ANY WARRANTY,\n"
                                        "without even the implied warranties of merchantability or fitness for a "
                                        "particular purpose."
                                        "Please see LICENCE.md for the full licence terms.")

async def setup(bot: commands.Bot):
    await bot.add_cog(Utils(bot))