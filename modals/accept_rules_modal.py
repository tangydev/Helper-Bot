import discord

from constants.verified_role import VERIFIED_ROLE


class AcceptRulesModal(discord.ui.Modal):
    def __init__(self, bot):
        super().__init__(title="Accept Rules")
        self.bot = bot

    answer = discord.ui.TextInput(
        label="Type 'accept' to accept the rules.",
        style=discord.TextStyle.short,
        required=True,
    )

    async def on_submit(self, interaction: discord.Interaction):
        if self.answer.value.lower() == "accept":
            try:
                await interaction.user.add_roles(
                    interaction.guild.get_role(VERIFIED_ROLE),
                    reason="Accepted the rules",
                )
                await interaction.response.send_message(
                    "<a:verify:1331487158489452626> You have accepted the rules. Welcome!",
                    ephemeral=True,
                )
            except Exception as e:
                await interaction.response.send_message(
                    f"An error occurred while assigning the verified role. Please DM <@726237123857874975>"
                    + e,
                    ephemeral=True,
                )
        else:
            await interaction.response.send_message(
                "Incorrect response. Please try again.", ephemeral=True
            )
