import asyncio
from src import Bot

def main():
    bot = Bot("irc.libera.chat", "6697", "pyirctemplate")
    bot.load_events()
    asyncio.run(bot.run())

if __name__ == "__main__":
    main()
