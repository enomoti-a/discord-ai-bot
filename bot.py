import discord
import requests
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai 
load_dotenv()
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

def get_meme():
  response = requests.get('https://meme-api.com/gimme')
  json_data = json.loads(response.text)
  return json_data['url']
def random_fact():
  response = requests.get('https://uselessfacts.jsph.pl/random.json')
  json_data = json.loads(response.text)
  return json_data['text']
def ask_ai(question):
  response = model.generate_content(question)
  return response.text
class MyClient(discord.Client):
  async def on_ready(self):
    print('Logged on as {0}!'.format(self.user))
  async def on_message(self, message):
   if message.author == self.user:
     return
   elif message.content.startswith('$hello'):
     await message.channel.send('Hello World!')
   elif message.content.startswith('$meme'):
     await message.channel.send(get_meme())
   elif message.content.startswith('$fact'):
     await message.channel.send(random_fact())
   elif message.content.startswith('$ask'):
     question = message.content[5:].strip()
     if question:
       async with message.channel.typing():
         response = ask_ai(question)
         await message.channel.send(response)
     else:
       await message.channel.send("Please provide a question after the $ask command.")  

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)
client.run(DISCORD_TOKEN)

