from discord.ext import commands
from discord import app_commands, Interaction

from .views import FirstStep

from dotenv import dotenv_values

config = dotenv_values("./bot/.env")

class Main(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
    
    @app_commands.command(
        name="send_announcment",
        description="Анонсируйте событие",
    )
    async def send_announcment(self, interaction: Interaction):
        view = FirstStep()
        user_roles = [role.id for role in interaction.user.roles]
        accepted_roles = [int(id) for id in config["ACCEPTED_ROLES_IDS"].split(",")]
        has_permissions = False
        for role in user_roles:
            if role in accepted_roles:
                has_permissions = True
                break
        if has_permissions:
            await interaction.response.send_message(view=view, ephemeral=True)
        else:
            await interaction.response.send_message(content="У вас недостаточно прав для использования данной комманды.")
