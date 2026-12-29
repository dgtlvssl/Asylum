import discord
from discord import app_commands
from discord.ext import commands
import asyncio
from error import GameError
from configuration import active_channel
from Actions import roll_action
from Actions.display_action import get_character_traits
from Views.character_card import character_card
from Reference.balance import Rarity_base

class roll_command(commands.Cog):
    @app_commands.command(name="roll",description="roll for a server member!")
    @app_commands.checks.cooldown(2,1)
    async def roll(self, interaction: discord.Interaction):
        if interaction.channel_id != active_channel:
            await interaction.response.send_message(f"Stop using the bot im testing you bum <@{interaction.user.id}>")
            return
        await interaction.response.defer()

        try:
            character = await asyncio.to_thread(roll_action.roll, interaction.user.id)
            traits = await asyncio.to_thread(get_character_traits, character["Id"])
            rolls,maxr =  await asyncio.to_thread(roll_action.get_rolls, interaction.user.id)
        except GameError as e:
            await interaction.followup.send(f"{e}", ephemeral=True)
            return
        await create_embed(character,traits,rolls,maxr,interaction)
        #await interaction.followup.send(f"{character["Username"]}") used to test remove later


async def create_embed(character,traits, rolls,maxr,interaction: discord.Interaction): #this needs to be rewritten bruh
    
    embed = discord.Embed(
        title=f"{character["Username"]} ({character["Display"]})",
        colour=discord.Color.from_str(Rarity_base[character["Rarity"]].color)
    )
    embed.add_field(name="",value=f"**Rarity:** {character['Rarity']} {Rarity_base[character['Rarity']].icon}!",inline=False)
    embed.add_field(
        name="",
        value=f"🌕 Origin: **{', '.join(traits['Origin'])}**" ,
        inline=False
    )
    embed.add_field(
        name="",
        value=f"☀️ Class: **{', '.join(traits['Class'])}**",
        inline=False
    )
    

    embed.set_image(url=character["Url"])
    embed.set_footer(text=f"rolled by {interaction.user.display_name}! ({rolls}/{maxr} rolls left)", icon_url=interaction.user.display_avatar.url)
    
    view = character_card(character,embed)
    
    view.message = await interaction.followup.send(embed=embed,view=view,wait=True)
    

async def setup(bot):
    await bot.add_cog(roll_command())