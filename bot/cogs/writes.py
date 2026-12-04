from discord.ext import commands
from discord import app_commands
from discord import Interaction
from db_types import User
import logging
import traceback

class Writes(commands.GroupCog, group_name="merits"):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    async def in_db(self, user: User) -> None:
        response = await self.bot.db["users"].find_one({"_id": user["_id"]})
        if not response:
            print(await self.bot.db["users"].insert_one(user))

    async def sys_upload(self, system: str) -> None:
        response = await self.bot.db["systems"].find_one({"_id": system})
        if not response:
            print(await self.bot.db["systems"].insert_one({
                "_id": system
            }))


    @app_commands.command(name="post", description="Post your merits for our log")
    async def merits_post(self, ctx: Interaction, merits: int, system: str, method: str):
        print(f"Merits received: {merits} merits from {system} by {method}, posted by {ctx.user.name}")
        submitter: User = {
            "_id": ctx.user.name,
            "allegiance": "Nakato Kaine",
            "affiliations": [],
            "joinedAt": ctx.user.joined_at, # *member* creation time
            "lastActivity": ctx.created_at # *interaction* creation time
        }
        try:
            await self.in_db(submitter) # check that the user is in the DB. If not, insert it
        except:
            logging.critical("DB transaction failure on user writing or checking")
            traceback.print_exc()
        try:
            await self.sys_upload(system) # check that the system exists in DB. If not, insert it
        except:
            logging.critical("DB transaction failure on user writing or checking")
            traceback.print_exc()

        try:
            feedback = await self.bot.db["contributions"].insert_one({
                "userName": ctx.user.name,
                "systemName": system,
                "merits": merits,
                "method": method,
                "contributedAt": ctx.created_at
            })
        except:
            logging.critical("Critical DB write failure")
            traceback.print_exc()
            await ctx.response.send_message("Database didn't acknowledge receipt. Ping Ockhamsstubble and link this message.")
        await ctx.response.send_message("Merits received. Nakato Kaine thanks you!")

    async def write_members_list_to_file(self, members: list[User]):
        with open("members.txt", "w") as file:
            for member in members:
                file.write(f"User: {member["_id"]} is a {member["allegiance"]} pledge who joined on {member["joinedAt"]}")


    @app_commands.command(name="sync_members", description="Add all new Members to the database")
    async def sync_members(self, ctx: Interaction):
        await ctx.response.send_message("Syncing...")
        member_list: list[User] = []
        guild = ctx.guild
        print(f"Received sync request from {guild.name}. Syncing...")
        for member in guild.members:
            role_names = {role.name for role in member.roles}
            is_operative = "Operative" in role_names
            missing_required_role = (
                "Kaine Pledge Verified" not in role_names or "Human" not in role_names
            )
            if "Bot" in role_names or (missing_required_role and not is_operative):
                """The objective here is to only care about Kaine pledges, and exclude bots and non-Kainites.
                But some of the earliest server members don't have the Human role. I think all of those members are Operatives,
                however, so this should solve it."""
                print(f"Member {member.name} skipped. Their roles are {role_names}")
                continue
            member_list.append({
                "_id": member.name,
                "allegiance": "Nakato Kaine",
                "affiliations": [],
                "joinedAt": member.joined_at,
                "lastActivity": member.joined_at  # required for upload, currently unused until I can reliably determine last activity
            })
            print(f"Appended {member.name}")
        await self.write_members_list_to_file(member_list)



async def setup(bot: commands.Bot):
    await bot.add_cog(Writes(bot))