import discord
import sqlite3
import asyncio
import io
from Reference.balance import Rarity
from Actions.claim_action import claim_character
from Shitsets.radar import draw_radar
from error import GameError, ExtinctionError

class character_card(discord.ui.View):
    showing_stats = False

    def __init__(self, character, embed=None):
        super().__init__(timeout=125)
        self.Character = character
        self.showing_stats = False
        self.claimed = None
        self.claim_lock = asyncio.Lock()
        self.message : discord.Message | None
        self.embed : discord.Embed | None = embed 

    @discord.ui.button(
        label="Claim",
        emoji="📖",
        style=discord.ButtonStyle.success,
        row=0
    )
    async def Claim(self, interaction, button):
        await interaction.response.defer(ephemeral=True)
        async with self.claim_lock:
            if self.claimed is not None:
                if self.claimed == interaction.user.id:
                    await interaction.followup.send("You **already** claimed this character!",ephemeral=True)
                else:
                    await interaction.followup.send("Better luck next time, this character was already claimed!",ephemeral=True)
                return
            
            try:
                result = await asyncio.to_thread(claim_character,interaction.user.id,self.Character["Id"])


            except sqlite3.Error as error:
                print(f"error while claiming: {error}")
                await interaction.followup.send("DataBase error", ephemeral=True)
                return
            
            except ExtinctionError as error:
                button.disabled = True
                button.label = "Extinct!"
                await interaction.message.edit(view=self)
                return
            except GameError as error:
                await interaction.followup.send(str(error),ephemeral=True)
                return
        
            self.claimed = interaction.user.id
        button.label = "CLAIMED!"
        button.disabled = True
        if not self.embed is None:
            self.embed.set_author(
                    name=f"Claimed by {interaction.user.display_name}.",
                    icon_url=interaction.user.display_avatar.url
                )
            shown : discord.Embed = self.embed.copy()
            if self.showing_stats:
                self.embed.set_image(url="attachment://radar.png")
        await interaction.message.edit(view=self, embed=self.embed)
        await interaction.followup.send(f"**{interaction.user.display_name} has claimed, {self.Character['Username']}**! ({result} claims left.)")

    @discord.ui.button(
        label="\u200bInspect\u200b",
        emoji="🔍",
        style=discord.ButtonStyle.red,
        row=0
    )
    async def inspect(self,interaction,button):
        await interaction.response.defer()
        embed = interaction.message.embeds[0].copy()
        if not self.showing_stats:

            
            picture = await asyncio.to_thread(draw_radar, self.Character)
            embed.set_image(url="attachment://radar.png")
            button.label = "Main profile"
            button.emoji = "🔙"
            await interaction.edit_original_response(embed=embed,attachments=[discord.File(io.BytesIO(picture),filename="radar.png")],view=self)
            self.showing_stats = True
        else:
            embed.set_image(url=self.Character["Url"])
            button.label = "Inspect"
            button.emoji = "🔍"
            await interaction.edit_original_response(embed=embed,attachments=[],view=self)
            self.showing_stats = False 

















    async def on_timeout(self):
        for item in self.children:
            if isinstance(item,discord.ui.Button):
                item.disabled = True
        if self.message:
            try:
                await self.message.edit(view=self)
            except discord.NotFound:
                pass
            except discord.HTTPException as error:
                print(f"Failed to disable roll as : {error}")