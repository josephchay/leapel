class LaserGroup:
    def __init__(self, members: list = None):
        self.members = [] if members is None else members

    def add(self, platform):
        self.members.append(platform)

    def remove(self, platform):
        self.members.remove(platform)

    def __iter__(self):
        return iter(self.members)

    def __getitem__(self, item):
        return self.members[item]

    def __len__(self):
        return len(self.members)

    def empty(self):
        self.members.clear()


class Laser:
    def __init__(self, pos, speed):
        self.pos = pos
        self.speed = speed
