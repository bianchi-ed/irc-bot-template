def command(name: str):
    def wrapper(func):
        func._command_name = name
        return func
    return wrapper