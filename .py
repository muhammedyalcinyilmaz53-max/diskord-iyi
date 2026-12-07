import discord
from discord.ext import commands
import requests
import pyttsx3
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='', intents=intents)
@bot.command()
async def start(ctx):
    await ctx.send("Merhaba! Ben senin botunum. Nasıl yardımcı olabilirim?")
def rastgelebilgiver():
    url = f"https://uselessfacts.jsph.pl/api/v2/facts/random"
    response = requests.get(url)
    if response.status_code == 200:
       data = response.json() 
       return data.get("text", "Bilgi alınamadı.")  
    else:
        return " bilgi alınırken bir hata oluştu."
def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
@bot.command()
async def bilgiver(ctx):
    weather_info = rastgelebilgiver()
    await ctx.send(weather_info)
    speak(weather_info)
bot.run('MTQ5NzYZNzAwNzEwOTkxNDY1NQ.Gnk9e.ywU0JUH7KE4fs2b2yz2qnnjF-1-wZzX3eN1Pgo')
