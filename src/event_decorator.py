def event(name: str):
    def wrapper(func):
        func._event_name = name
        return func
    return wrapper
