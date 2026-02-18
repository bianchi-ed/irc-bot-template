class Message:
    def __init__(self, raw_message:str):
        self.raw_message = raw_message
        self.prefix = ''
        self.command = ''
        self.params = []
        self.trailing = ''
        self.parse_message(raw_message)

    def parse_message(self, message: str):
        if not message:
            return

        remainder = message
        if remainder.startswith(":"):
            self.prefix, remainder = remainder[1:].split(" ", 1)

        if " :" in remainder:
            remainder, self.trailing = remainder.split(" :", 1)

        parts = remainder.split()
        self.command = parts[0] if parts else ''
        self.params = parts[1:] if len(parts) > 1 else []