from discord.ext impord commands
impord random

bot - commands.bot(command_prefix-"?")

@bot.event
async def on_ready():

    print("Bot kullanılabilir.")

@bot.command()
async def zar(ctx):

    sayi = random.randint(1, 6)
    await ctx.send(f"Zar sonucu: {sayi}")

@bot.command()
async def selam(ctx):

    await ctx.send(f"Merhaba {ctx.author.mention}!")

bot.run("TOKEN")
