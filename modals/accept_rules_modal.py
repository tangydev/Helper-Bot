import random

import discord
from discord.ui import Button, View


from constants.verified_role import VERIFIED_ROLE

class WelcomeView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="Click here to say hi!",
        style=discord.ButtonStyle.primary,
        emoji="👋",
        custom_id="welcome:hi"
    )
    async def hi_button(self, interaction: discord.Interaction, button: discord.Button):
        welcome_embed = discord.Embed()
        welcome_embed.set_author(
            name=f"{interaction.user.display_name} says...",
            icon_url=interaction.user.display_avatar.url,
        )
        welcome_embed.set_image(url=await get_random_greeting_url())
        
        # Disable the button after use
        button.disabled = True
        await interaction.message.edit(view=self)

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

                general_chat_channel = self.bot.get_channel(
                    int(self.bot.config["GENERAL_CHAT_CHANNEL_ID"])
                )

                if general_chat_channel:
                    await general_chat_channel.send(
                        f"Welcome {interaction.user.mention} to Kitty!",
                        view=WelcomeView()
                    )


            except Exception as e:
                print(f"Error assigning role to new user: {e}")


async def get_random_greeting_url() -> str:
    random_urls = [
        "https://i.imgur.com/1rUAKYF.gif",
        "https://i.imgur.com/rXZSUvA.png",
        "https://i.imgur.com/pRUXhb6.png",
        "https://i.imgur.com/GB47Cs8.png",
        "https://i.imgur.com/5Z45fLK.png",
        "https://i.imgur.com/8ZDXKYK.png",
        "https://i.imgur.com/oEZvQpj.png"
    ]

    return random.choice(random_urls)

    