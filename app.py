import discord
import os
from discord.ext import commands
from dotenv import load_dotenv
from modals.accept_rules_modal import WelcomeView
from views.information_view import InformationView


class Bot(commands.Bot):
    def __init__(self):
        load_dotenv()
        intents = discord.Intents.all()
        intents.message_content = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self) -> None:
        self.add_view(InformationView(self))
        self.add_view(WelcomeView())

        for cog in ["cogs.information_cog", "cogs.welcome_cog", "cogs.admin_cog"]:
            await self.load_extension(cog)
            print(f"{cog} loaded successfully.")

    async def on_ready(self):
        await self.tree.sync()
        print(f"{self.user} has connected to Discord!")


bot = Bot()

if __name__ == "__main__":
    bot.run(os.getenv("DISCORD_BOT_TOKEN"))
