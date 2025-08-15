import discord

from constants.verified_role import VERIFIED_ROLE
from modals.accept_rules_modal import AcceptRulesModal


class InformationView(discord.ui.View):
    def __init__(self, bot):
        super().__init__(timeout=None)
        self.bot = bot

    @discord.ui.button(
        label="Accept Rules",
        style=discord.ButtonStyle.primary,
        custom_id="accept_rules",
        emoji="<a:verify:1331487158489452626>",
    )
    async def accept_rules(
        self, interaction: discord.Interaction, button: discord.ui.Button
    ):
        modal = AcceptRulesModal(self.bot)
        if not interaction.user.get_role(VERIFIED_ROLE):
            await interaction.response.send_modal(modal)
        else:
            await interaction.response.send_message(
                "<a:verify:1331487158489452626> You have already accepted the rules.",
                ephemeral=True,
            )
