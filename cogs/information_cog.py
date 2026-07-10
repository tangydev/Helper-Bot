import discord
from discord.ext import commands
from discord import Embed, app_commands

from constants.rules import get_rules_embed
from views.information_view import InformationView


class InformationCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="show_emojis", description="Shows all emojis in the server")
    @app_commands.checks.has_role("Admin")
    async def show_emojis(self, interaction: discord.Interaction):
        emoji_list = [f"<:{emoji.name}:{emoji.id}>" for emoji in interaction.guild.emojis]
        emoji_string = " ".join(emoji_list)
        print(emoji_string)
        await interaction.response.send_message("Printed to the console", ephemeral=True) 

    @app_commands.command(name="post_rules", description="Displays rules embed")
    @app_commands.checks.has_role("Admin")
    async def post_rules_embed(self, interaction: discord.Interaction):
        await interaction.channel.send(
            embed=get_rules_embed(),
            view=InformationView(self.bot),
        )
        await interaction.response.send_message(f"Embed posted", ephemeral=True)


async def setup(bot: commands):
    await bot.add_cog(InformationCog(bot))
