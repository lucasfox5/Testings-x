from discord.ext import commands
import discord, requests, random, asyncio, os

with open('cookies.txt', 'r') as cookies:
    cookies1 = cookies.read().splitlines()

bot = commands.Bot(command_prefix='.?', intents=discord.Intents.default())

@bot.event
async def on_ready():
    print('Bot is online!')

def follow_user(cookie, prox, userid):
    try:
        with requests.session() as session:
            proxy = {'http': prox, 'https': prox}
            session.cookies['.ROBLOSECURITY'] = cookie

            # Get CSRF token
            r = session.get("https://www.roblox.com/home")
            token = r.text.split("Roblox.XsrfToken.setToken('")[1].split("');")[0]
            session.headers['x-csrf-token'] = token

            # Follow user
            session.post(
                f'https://friends.roblox.com/v1/users/{userid}/follow',
                proxies=proxy
            )
    except:
        pass

def add_user(cookie, userid):
    try:
        with requests.session() as session:
            session.cookies['.ROBLOSECURITY'] = cookie

            r = session.get("https://www.roblox.com/home")
            token = r.text.split("Roblox.XsrfToken.setToken('")[1].split("');")[0]
            session.headers['x-csrf-token'] = token

            session.post(
                f'https://friends.roblox.com/v1/users/{userid}/request-friendship'
            )
    except:
        pass

@bot.command()
async def follow(ctx, userId):
    await ctx.send(f'<@{ctx.author.id}>, follow bot started!')

    # Fetch proxies
    prox = requests.get(
        'https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=150000&country=all&ssl=all&anonymity=all'
    ).text.splitlines()

    for cookie in cookies1:
        proxy = random.choice(prox)
        await asyncio.to_thread(follow_user, cookie, proxy, userId)
        await asyncio.sleep(0.01)

@bot.command()
async def friends(ctx, userId):
    await ctx.send(f'<@{ctx.author.id}>, friend bot started!')

    for cookie in cookies1:
        await asyncio.to_thread(add_user, cookie, userId)
        await asyncio.sleep(0.01)

# Load token safely
TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)

