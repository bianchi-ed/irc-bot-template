# irc-bot-template

A minimal IRC bot template with a decorator-based event/command system. This is a work in progress.

## Usage

```
python main.py
```

By default `main.py` connects to `irc.libera.chat` on port `6697` (TLS). Change the host, port, and nick in `main.py`:

```python
# main.py

from src import Bot

bot = Bot("irc.libera.chat", "6697", "mynick")
bot.load_events()
asyncio.run(bot.run())
```

`bot.run()` uses TLS (`client.connect_tls()`). The client also has a `client.connect()` method for plaintext connections, but there's no bot-level flag for it yet.

## Events

Handlers live in `src/event.py`. Decorate a method with `@event("<COMMAND>")` where `<COMMAND>` is any IRC command or numeric from [RFC 1459](https://datatracker.ietf.org/doc/html/rfc1459) / [RFC 2812](https://datatracker.ietf.org/doc/html/rfc2812). The bot dispatches incoming messages to matching handlers automatically.

### Event examples

`PING`: Check if the client is alive ([RFC 2812 - 3.7.2](https://datatracker.ietf.org/doc/html/rfc2812#section-3.7.2)).

```python
@event("PING")
async def on_ping(self, message):
    token = message.trailing or message.params[0]
    await self.bot.client.send(f"PONG :{token}")
```

`001` (RPL_WELCOME): Sent by the server after a successful connection ([RFC 2812 - 5.1](https://datatracker.ietf.org/doc/html/rfc2812#section-5.1)). Used here to auto-join #python channel as an example.

```python
@event("001")
async def on_welcome(self, message):
    await self.bot.client.send("JOIN #python")
```

### Adding new handlers

Add a method to the `Event` class, decorate it with the command you want. The `message` object has: `prefix` (nick!user@host), `command`, `params` (list), and `trailing` (text after `:`).


Example: Handle `433` (ERR_NICKNAMEINUSE) ([RFC 2812 - 5.2](https://datatracker.ietf.org/doc/html/rfc2812#section-5.2)) by appending an underscore.

```python
@event("433")
async def on_nick_in_use(self, message):
    self.bot.nick += "_"
    await self.bot.client.send(f"NICK {self.bot.nick}")
```

## Things to do

- Finish the `@command` decorator for custom bot commands
- Separate classes, decorators, and handlers into a cleaner project structure
- Plugin system to load event/command handlers from separate files
- Config file
- Add a TLS/plaintext flag to `Bot`
- Improve parse_message()