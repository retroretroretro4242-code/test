ARES ULTRA SECURITY (Python - discord.py)

Kurulum: pip install discord.py

ares.py

import discord from discord.ext import commands import datetime import
asyncio from collections import defaultdict

TOKEN = os.getenv("TOKEN")

intents = discord.Intents.all() bot = commands.Bot(command_prefix=“!”,
intents=intents)

================== AYARLAR ==================

JOIN_LIMIT = 5 # 5 saniyede maksimum giriş JOIN_TIME = 5 SPAM_LIMIT = 6
# 4 saniyede maksimum mesaj SPAM_TIME = 4

join_tracker = [] spam_tracker = defaultdict(list)

================= READY ==================

@bot.event async def on_ready(): print(“Ares Ultra Security Aktif”)
await bot.change_presence(activity=discord.Game(“AresProjects |
Guvenlik”))

================= ANTI RAID ==================

@bot.event async def on_member_join(member):

    hesap_yasi = datetime.datetime.utcnow() - member.created_at
    if hesap_yasi.days < 2:
        await member.kick(reason="Supheli yeni hesap")
        return

    now = datetime.datetime.utcnow().timestamp()
    join_tracker.append(now)

    recent = [t for t in join_tracker if now - t < JOIN_TIME]

    if len(recent) >= JOIN_LIMIT:
        for m in member.guild.members:
            if m.joined_at and (datetime.datetime.utcnow() - m.joined_at).seconds < 10:
                try:
                    await m.kick(reason="Raid korumasi")
                except:
                    pass

================= ANTI SPAM ==================

@bot.event async def on_message(message):

    if message.author.bot:
        return

    now = datetime.datetime.utcnow().timestamp()
    spam_tracker[message.author.id].append(now)

    spam_tracker[message.author.id] = [
        t for t in spam_tracker[message.author.id]
        if now - t < SPAM_TIME
    ]

    if len(spam_tracker[message.author.id]) >= SPAM_LIMIT:
        try:
            await message.author.timeout(
                datetime.timedelta(seconds=20),
                reason="Spam korumasi"
            )
            await message.channel.send(
                f"{message.author.mention} spam yaptigi icin susturuldu."
            )
        except:
            pass

        spam_tracker[message.author.id] = []

    if "http://" in message.content or "https://" in message.content:
        if not message.author.guild_permissions.administrator:
            await message.delete()
            await message.channel.send("Link paylasimi yasak.", delete_after=3)

    await bot.process_commands(message)

bot.run(TOKEN)
