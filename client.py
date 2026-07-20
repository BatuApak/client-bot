import discord

intents = discord.Intets.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():

    print("Bot başarıyla bağlandı.")

@client.event 
async def on_member_join(member):

    print(f"{member.name} sunucuya katıldı!")

@client.event
async def on_disconnect():

   print("Bağlantı Kesildi.")

client.run("TOKEN")
