class EventManager:

    def __init__(self):
        self.registered = []

    def register(self,name):
        if not name in self.registered: 
            self.registered.append(name)
            return True
        else: return False

    def deregister(self,name):
        if name in self.registered:
            self.registered.pop(self.registered.index(name))
            return True
        else: return False

    def get_num_registrations(self):
        return len(self.registered)


class LimitedEventManager(EventManager):

    def __init__(self, limit):
        self.limit = limit
        self.counter = 0
        super().__init__()

    def register(self, name):
        if not name in self.registered and self.counter < self.limit:
            self.registered.append(name)
            self.counter += 1
            return True
        else: return False

    def deregister(self, name):
        if name in self.registered:
            self.registered.pop(self.registered.index(name))
            self.counter -= 1
            return True
        else: return False