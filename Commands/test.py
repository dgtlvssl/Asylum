import discord
from discord import app_commands
from discord.ext import commands
from Database.Base import db_action
from Database.Character import add_character
class test_command(commands.Cog):
    @app_commands.command(name="test",description="Dont use")
    @app_commands.checks.cooldown(1,6)
    async def test(self, interaction: discord.Interaction):
        with db_action() as db:

            add_character(db,"13123412","Bro","broname","adasdadads")
        await interaction.response.send_message("Test works!", ephemeral=True)
        return



async def setup(bot):
    await bot.add_cog(test_command())