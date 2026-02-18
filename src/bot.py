from .client import Client
from .event import Event

class Bot:
    def __init__(self, host: str, port: int, nick: str):
        self.host = host
        self.port = port
        self.nick = nick
        self.client: Client | None = None
        self._events = {}
        self._commands = {}

    def load_events(self):
        instance = Event(self)
        for attr_name in dir(instance):
            attr = getattr(instance, attr_name)
            if hasattr(attr, '_event_name'):
                irc_command = attr._event_name
                if irc_command not in self._events:
                    self._events[irc_command] = []
                self._events[irc_command].append(attr)

    async def _dispatch(self, irc_command: str, message):
        for event in self._events.get(irc_command, []):
            await event(message)

    async def _listen(self):
        async for message in self.client.receive():
            await self._dispatch(message.command, message)
            print(message.raw_message)

    async def run(self):
        self.client = Client(self.host, self.port)
        await self.client.connect_tls()
        await self.client.send(f"NICK {self.nick}")
        await self.client.send(f"USER {self.nick} 0 * :{self.nick}")
        await self._listen()