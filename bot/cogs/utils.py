from discord.ext import commands


class Utils(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self._last_member = None

    @commands.command()
    async def ping(self, ctx, args):
        """Ping the bot. If it's alive, it'll respond."""
        if args:
            await ctx.send(args)
        else:
            await ctx.send("Pong!")
    