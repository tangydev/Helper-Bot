import discord


def get_rules_embed():
    """
    Returns a Discord embed containing the clan rules.
    """

    embed = discord.Embed(
        title="Clan Rules",
        description="These rules apply to our Discord server, in-game clan, and any external events or games we participate in. By joining, you agree to follow them.**\n\n⚠️ Breaking these rules may result in warnings or removal from the community.**",
    )

    embed.add_field(
        name="💚 I. General Conduct",
        value="* Language — We are an English-speaking community.\n* Respect — Be kind and welcoming. No bullying, belittling, or shaming others’ gear, levels, or playstyle. Everyone learns at their own pace.\n* Privacy — Do not share personal information (yours or others’) that could identify someone in real life. This includes photos, addresses, or contact info.\n* Spoilers — Avoid spoiling TV shows, movies, or other media.\n* Politics & Religion — Keep political and religious debates out of the clan.\n* No Impersonation — Do not pretend to be another player, a moderator, or Jagex staff.\n* Drama from Other Communities — Do not bring disputes from other clans or servers here.\n* Moderator Decisions — Our moderators are trusted members of the community. Their decisions are final. Attempting to “mod shop” by messaging multiple moderators is not allowed.",
        inline=False,
    )
    embed.add_field(
        name="⛔ II. Bannable Offenses",
        value="* Malicious Links & Scams — Members are strictly prohibited from posting unsafe, malicious, or suspicious links. Any form of phishing, scamming, doxxing, or other harmful activities is not tolerated. Unsolicited private messages to other members for any commercial, promotional, or suspicious purpose are also forbidden.\n* Harassment — No in-game ragging, luring, or any form of severe harassment. Friendly banter is fine, but if someone asks you to stop, you must stop.\n* Begging — Do not beg for GP or gear loans. Asking for a collateral-based loan is acceptable.\n* Advertisement — No promoting OSRS services that violate Jagex ToS.\n* NSFW Content — No sexual, explicit, or highly disturbing material.\n* Hate Speech — We have zero tolerance for racism, sexism, or any form of hate speech.",
        inline=False,
    )
    embed.add_field(
        name="<:raid:1406021511239696404> III. Raids & Loot Splits",
        value="* Splits by Default — All high-value drops from group content (raids, Nightmare, Corp, etc.) are split unless agreed otherwise.\n* 20M Minimum — Drops under 20M do not require a split.\n* FFA Rules — Free-for-all activities must be agreed upon before potting, preferably with screenshot proof.\n* Split Timing — Splits must be paid within 24 hours unless otherwise agreed.\n* We are not responsible for lost items or GP. Trade and lend at your own risk and please be careful who you talk to.",
        inline=False,
    )
    embed.add_field(
        name="<:Coins_10000:1406020315443761193> IV. Event & Giveaway Prizes",
        value="* Winners have 72 hours to contact the giveaway host to claim prizes.\n* Unclaimed prizes after this period are forfeited.",
        inline=False,
    )
    embed.add_field(
        name="<:warning:1406020759394193438> V. Warnings & Strikes",
        value="* You may receive up to 3 warnings before being kicked from the community.\n* Returning after a kick and continuing to break rules will result in a permanent ban with no appeal.\n* Serious offenses can result in an instant ban without warnings.",
        inline=False,
    )
    embed.add_field(
        name="<:discord:1406020425758019684> VI. Discord-Specific Rules",
        value="* No spamming or excessive pinging.\n* Use channels for their intended purposes.\n* No posting loud or flashing GIFs/videos that may cause discomfort.\n* Be mindful in voice chat. Read the vibe — if people are focusing on PvM or serious content, keep background chatter, loud noises, or excessive talking to a minimum.\n* Be considerate with the music bots. If people are listening, avoid overly loud, jarring, or obnoxious tracks unless everyone's on board with it.\n* We have soundboards enabled in the server. If using external soundboards, the audio clip should not break any of the rules listed above. Inappropriate soundboards may result in a ban.",
        inline=False,
    )
    return embed
