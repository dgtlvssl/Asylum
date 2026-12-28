import discord
from discord import app_commands
from discord.ext import commands
from Database.Base import db_action
from Database.Character import add_character
from configuration import active_server
class sync_command(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    @app_commands.command(name="sync",description="Dont use")
    @app_commands.checks.cooldown(1,6)
    @app_commands.checks.has_permissions(administrator=True)
    async def sync(self, interaction: discord.Interaction):
        guild = self.bot.get_guild(active_server)
        await interaction.response.defer()
        if guild is None:
            await interaction.followup.send("Update your configuration file, active server not found!")
            return
        members= []
        async for member in guild.fetch_members(limit=None):
            if member.bot:
                continue
            members.append(member)
        with db_action() as db:
            for m in members:
                add_character(db,m.id,m.name,m.display_name,m.display_avatar.url)
        
        await interaction.followup.send("Successfuly stole all of the members shit and put it in the data base!")














async def setup(bot):
    await bot.add_cog(sync_command(bot))