import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

command_list = ["roll","test","sync","display","edit"]

class bot(commands.Bot):
    async def setup_hook(self):
        from Database.Setup import create_tables
        create_tables()
        for command in command_list:
            await self.load_extension("Commands."+ str(command))
        await self.tree.sync()

client = bot(command_prefix=">", intents=intents)
@client.tree.error
async def command_error(interaction : discord.Interaction, e):
    if isinstance(e, discord.app_commands.CommandOnCooldown):
        rem = e.retry_after
        msg = f"Stop spamming bum, wait {rem:.1f} seconds."
        if interaction.response.is_done():
            await interaction.followup.send(msg, ephemeral=True)
        else:
            await interaction.response.send_message(msg, ephemeral=True)
        return
    elif isinstance(e, discord.app_commands.MissingPermissions):
        msg = f"You lack necessary permission for this command..."
        await interaction.response.send_message(msg, ephemeral=True)
        return
    import traceback
    traceback.print_exception(type(e),e,e.__traceback__)


with open("token.txt", "r", encoding="utf-8") as file:
    token = file.readline()
if token:
    client.run(token)