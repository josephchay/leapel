class CircleGroup:
    def __init__(self, members: list = None):
        """
        Stores the spark members

        :param members: The existing Spark members
        """

        self.members = [] if members is None else members

    def add(self, member: object):
        """
        Add a particle to the group

        :param member: The particle to add
        :type member: Particle object
        """

        self.members.append(member)

    def remove(self, member: object):
        """
        Remove a particle from the group

        :param member: The particle to remove
        :type member: Particle object
        """

        self.members.remove(member)

    def pop(self, index: int):
        """
        Remove a particle from the group by index

        :param index: The index of the particle to remove
        :type index: int
        """

        if 0 <= index < len(self.members):
            del self.members[index]
        else:
            raise IndexError("Index out of range")

    def __iter__(self):
        return iter(self.members)

    def __len__(self):
        return len(self.members)

    def empty(self):
        """
        Remove all particles from the group
        """

        self.members.clear()


class Circle(object):
    def __init__(self, pos, radius, border, speed, color):
        self.pos = list(pos)
        self.radius = radius
        self.border = border
        self.speed = speed
        self.color = color
