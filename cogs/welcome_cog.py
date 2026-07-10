import os
from random import random

import discord
from discord.ext import commands
from discord import Embed, app_commands

from constants.rules import get_rules_embed
from views.information_view import InformationView


class WelcomeCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    # @commands.Cog.listener()
    # async def on_message(self, message):
    #     if message.author.bot:
    #         return

    #     emoji_id = ""
    #     if message.channel.id == int(os.getenv('DROPCHIEVEMENTS_CHANNEL_ID')):
    #         if message.attachments:
    #             emoji_id = get_random_drop_emoji()
    #     elif message.channel.id == int(os.getenv('FLOOFS_CHANNEL_ID')):
    #         if message.attachments:
    #             emoji_id = get_random_floof_emoji()
    #     else:
    #         return

    #     await message.add_reaction(emoji_id)

def get_random_drop_emoji():
    emotes = [
        "<:cuteuwu:1003774821378818159>",
    ]

    return random.choice(emotes)

def get_random_floof_emoji():
    return ""

async def setup(bot: commands):
    await bot.add_cog(WelcomeCog(bot))
