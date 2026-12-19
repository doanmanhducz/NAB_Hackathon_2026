"""Tiny in-memory route table for a synthetic demo, not an HTTP server."""
from directory import display_name


class Portal:
    def __init__(self):
        self.routes = {}

    def get(self, path):
        def register(handler):
            self.routes[path] = handler
            return handler
        return register


app = Portal()


@app.get('/summary')
def summary(first, last):
    return display_name(first, last)
