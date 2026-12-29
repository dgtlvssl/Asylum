import discord
from discord import app_commands
from discord.ext import commands
from typing import Optional
import asyncio
from Actions.edit_action import edit_character,give_trait
from error import GameError
from Reference.stats import Stats
from Reference.traits import trait_type

from Reference.balance import Rarity_base as rarity_list



Stat = Optional[app_commands.Range[int,0,200]]
Nam = Optional[app_commands.Range[str,0,15]]

class edit_command(commands.Cog):
    @app_commands.command(name="edit",description="admin command")
    @app_commands.checks.cooldown(1,2)
    @app_commands.checks.has_permissions(administrator=True)
    @app_commands.choices(rarity=[app_commands.Choice(name=f"{ext.icon} {key}",value=key) for key,ext in rarity_list.items()])
    async def edit(self, interaction: discord.Interaction, character: discord.Member, rarity: Nam = None,aggression: Stat = None, influence: Stat = None, kindness: Stat = None,intellect: Stat = None, bait: Stat = None, shameless: Stat = None,quirky: Stat = None, charisma: Stat = None):
        await interaction.response.defer(ephemeral=True)
        if rarity not in rarity_list.keys():
            rarity = None
        vals = [rarity,aggression,charisma,influence,kindness,quirky,shameless,intellect,bait,]
        nams = ["Rarity", *Stats]
        var = dict(zip(nams,vals))
        var2 ={name: value for name, value in var.items() if value is not None}
        try:
            row = await asyncio.to_thread(edit_character, character.id, var2)
        except GameError as error:
            await interaction.followup.send(str(error), ephemeral=True)
            return
        sum = "\n".join(f"{name}: **{row[name]}**" for name in var2)
        await interaction.followup.send(f"**{row['Username']}**\n{sum}", ephemeral=True)

    @app_commands.command(name="give_trait",description="admin command")
    @app_commands.checks.cooldown(1,2)
    @app_commands.choices(trait_type=[app_commands.Choice(name=n.value,value=n.value)  for n in list(trait_type) ])
    async def give_trait(self, interaction: discord.Interaction, character: discord.Member, trait_type: Optional[str] , trait: Optional[str]):
        await interaction.response.defer(ephemeral=True)
        try:
            await asyncio.to_thread(give_trait, character.id, trait_type,trait)
        except GameError as error:
            await interaction.followup.send(str(error), ephemeral=True)
            return
        sum = f"Added {trait_type}: {trait} to character."
        await interaction.followup.send("sum", ephemeral=True)

        
        


async def setup(bot):
    await bot.add_cog(edit_command())