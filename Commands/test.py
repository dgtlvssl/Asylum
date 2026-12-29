import discord
from discord import app_commands
from discord.ext import commands



class test_command(commands.Cog):
    @app_commands.command(name="test",description="Dont use")
    @app_commands.checks.cooldown(1,6)
    async def test(self, interaction: discord.Interaction):
        await interaction.response.send_message("Test works!", ephemeral=True)
        return



async def setup(bot):
    await bot.add_cog(test_command())