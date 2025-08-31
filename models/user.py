class User:
    def __init__(self, id, name, role, has_paid=True):
        self.id = id
        self.name = name
        self.role = role
        self.has_paid = has_paid
