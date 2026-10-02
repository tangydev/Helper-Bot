import discord
from discord.ext import commands
from discord import Embed, app_commands

from constants.verified_role import VERIFIED_ROLE

KICK_BATCH_SIZE = 10


def format_member(member: discord.Member) -> str:
    joined = discord.utils.format_dt(member.joined_at, "R") if member.joined_at else "unknown"
    return f"{member.mention} (`{member}` / `{member.id}`) - joined {joined}"


class ConfirmKickView(discord.ui.View):
    def __init__(self, invoker: discord.abc.User, members: list[discord.Member]):
        super().__init__(timeout=120)
        self.invoker = invoker
        self.members = members
        self.message: discord.InteractionMessage | None = None

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        if interaction.user.id != self.invoker.id:
            await interaction.response.send_message(
                "Only the admin who ran this command can confirm it.", ephemeral=True
            )
            return False
        return True

    async def on_timeout(self):
        if self.message:
            await self.message.edit(content="Timed out. No one was kicked.", view=None)

    @discord.ui.button(label="Confirm Kick", style=discord.ButtonStyle.danger)
    async def confirm(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.stop()
        await interaction.response.edit_message(content="Kicking...", embed=None, view=None)

        kicked, skipped = [], []
        for member in self.members:
            # Re-check in case they verified or left while we waited for confirmation
            current = interaction.guild.get_member(member.id)
            if current is None:
                skipped.append(f"{format_member(member)} - no longer in server")
                continue
            if current.get_role(VERIFIED_ROLE):
                skipped.append(f"{format_member(current)} - verified since listing")
                continue

            try:
                await current.kick(reason=f"Unverified cleanup by {interaction.user}")
                kicked.append(format_member(current))
                print(f"Kicked unverified member {current} ({current.id}) by {interaction.user}")
            except discord.HTTPException as e:
                skipped.append(f"{format_member(current)} - failed: {e}")
                print(f"Failed to kick {current} ({current.id}): {e}")

        embed = Embed(title="Unverified Cleanup Results", color=discord.Color.red())
        embed.add_field(
            name=f"Kicked ({len(kicked)})",
            value="\n".join(kicked) or "None",
            inline=False,
        )
        if skipped:
            embed.add_field(
                name=f"Skipped ({len(skipped)})",
                value="\n".join(skipped),
                inline=False,
            )
        await interaction.edit_original_response(content=None, embed=embed)

    @discord.ui.button(label="Cancel", style=discord.ButtonStyle.secondary)
    async def cancel(self, interaction: discord.Interaction, button: discord.ui.Button):
        self.stop()
        await interaction.response.edit_message(
            content="Cancelled. No one was kicked.", embed=None, view=None
        )


class AdminCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="kick_unverified",
        description=f"Kicks up to {KICK_BATCH_SIZE} members without the verified role (asks for confirmation)",
    )
    @app_commands.checks.has_role("Admin")
    async def kick_unverified(self, interaction: discord.Interaction):
        unverified = [
            member
            for member in interaction.guild.members
            if not member.bot and not member.get_role(VERIFIED_ROLE)
        ]
        unverified.sort(key=lambda m: m.joined_at or discord.utils.utcnow())
        batch = unverified[:KICK_BATCH_SIZE]

        if not batch:
            await interaction.response.send_message(
                "No unverified members found.", ephemeral=True
            )
            return

        embed = Embed(
            title="Confirm Unverified Cleanup",
            description="\n".join(format_member(m) for m in batch),
            color=discord.Color.orange(),
        )
        embed.set_footer(
            text=f"Showing {len(batch)} of {len(unverified)} unverified members (oldest joins first)"
        )

        view = ConfirmKickView(interaction.user, batch)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)
        view.message = await interaction.original_response()


async def setup(bot: commands):
    await bot.add_cog(AdminCog(bot))
