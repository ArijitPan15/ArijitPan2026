"""Dispatch named in-process events to subscribed callbacks."""

from collections import defaultdict

class Dispatcher:
    def __init__(self):
        self.listeners=defaultdict(list)
    def subscribe(self,event,callback):
        self.listeners[event].append(callback)
    def emit(self,event,payload):
        for callback in tuple(self.listeners[event]):
            callback(payload)

def scenario():
    received=[]
    bus=Dispatcher()
    bus.subscribe("created",received.append)
    bus.emit("created",7)
    bus.emit("deleted",9)
    return received


def test():
    assert scenario()==[7]


if __name__ == "__main__":
    test()
