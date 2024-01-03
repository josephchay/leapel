import pygame


class PlatformGroup:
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

    def check_sides(self, point):
        status = []
        for member in self.members:
            status.append(member.check_side(point))

        return status

    def sign(self, num) -> int:
        return num / abs(num) if num != 0 else 1


class Platform:
    def __init__(self, start_pos: list | tuple, end_pos, color, width=1):
        self.start_pos = start_pos
        self.end_pos = end_pos
        self.color = color
        self.width = width

    def draw(self, surf):
        pygame.draw.line(surf, self.color, self.start_pos, self.end_pos, self.width)

    def check_side(self, point) -> bool:
        """
        Checks which side of the line the point is on.

        :param point: The point to check
        :return: bool
        """

        return (self.end_pos[0] - self.start_pos[0]) * (point[1] - self.start_pos[1]) - (self.end_pos[1] - self.start_pos[1]) * (point[0] - self.start_pos[0])
