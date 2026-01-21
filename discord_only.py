from dotenv import load_dotenv
import discord
import os


#Load enviroment
load_dotenv()

#Setup intents
intents = discord.Intents.default()
intents.message_content = True #Ensure that bot can read msg content

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send('Hello!')

client.run(os.getenv('TOKEN'))

    


