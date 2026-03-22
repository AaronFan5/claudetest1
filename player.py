class Player:
    def __init__(self, champion, dependencies=None):
        self.champion = champion
        self.dependencies = dependencies or []
        self.state = "locked in"

    def int_lane(self):
        self.state = "feeding"

    def win_lane(self):
        self.state = "honor 5"

    def carry_lane(self):
        return all(dep.state == "honor 5" for dep in self.dependencies)
