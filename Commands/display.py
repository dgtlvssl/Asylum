import discord
from discord import app_commands
from discord.ext import commands
import asyncio
import io
from Actions.display_action import get_character
from error import GameError
from Reference.balance import Rarity_base
from Shitsets.radar import draw_radar
class display_command(commands.Cog):
    @app_commands.command(name="display",description="Display character stats")
    @app_commands.checks.cooldown(1,2)
    @app_commands.checks.has_permissions(administrator=True)
    async def display(self, interaction: discord.Interaction, character: discord.Member):
        await interaction.response.defer(ephemeral=False)
        try:
            char = await asyncio.to_thread(get_character, character.id)
        except GameError as e:
            await interaction.followup.send(f"{e}", ephemeral=True)
            return
        if char is None:
            await interaction.followup.send(f"Chracter not found!", ephemeral=True)
            return
        await create_embed(char,interaction)
        
        

async def create_embed(character,interaction):
    embed = discord.Embed(
            title=f"{character["Username"]} ({character["Display"]})",
            colour=discord.Color.from_str(Rarity_base[character["Rarity"]].color)
    )
    embed.add_field(name="",value=f"**Rarity:** {character['Rarity']} {Rarity_base[character['Rarity']].icon}!",inline=False)
    embed.add_field(
        name="",
        value="🌕 Origin: test",
        inline=True
    )
    embed.add_field(
        name="",
        value="☀️ Class: test",
        inline=True
    )
    
    embed.set_thumbnail(url=character["Url"])
    picture = await asyncio.to_thread(draw_radar, character)
    embed.set_image(url="attachment://radar.png")
    await interaction.edit_original_response(embed=embed,attachments=[discord.File(io.BytesIO(picture),filename="radar.png")])
async def setup(bot):
    await bot.add_cog(display_command())