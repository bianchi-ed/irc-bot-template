from .event_decorator import event

class Event:
    def __init__(self, bot):
        self.bot = bot

    @event("PING")
    async def on_ping(self, message):
        token = message.trailing or message.params[0]
        await self.bot.client.send(f"PONG :{token}")  
    
    @event("001")
    async def on_welcome(self, message):
        await self.bot.client.send("JOIN #python")