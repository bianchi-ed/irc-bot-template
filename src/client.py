import asyncio
import ssl
from .message import Message

class Client:
    def __init__(self, host:str, port:int):
        self.host = host
        self.port = port
        self.reader = None
        self.writer = None

    async def connect(self):
        self.reader, self.writer = await asyncio.open_connection(self.host, self.port)

    async def connect_tls(self):
        ssl_context = ssl.create_default_context()
        self.reader, self.writer = await asyncio.open_connection(self.host, self.port, ssl=ssl_context)

    async def send(self, line: str):
        self.writer.write(f"{line}\r\n".encode())
        await self.writer.drain()

    async def receive(self):
        buffer = ""
        while True:
            data = await self.reader.read(1024)
            if not data:
                break
            buffer += data.decode("utf-8")
            lines = buffer.split("\r\n")
            buffer = lines.pop()
            for line in lines:
                if line:
                    yield Message(line)