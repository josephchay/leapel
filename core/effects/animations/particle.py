from core.utils import blit_center, swap_color


class ParticleGroup:
    def __init__(self, imgs: list, members: list = None):
        """
        Stores the images that will be picked from to create a particle, and all the existing members

        :param imgs: The images to pick from
        :type imgs: list
        :param members: The existing Particle members. If None, an empty list is created
        """

        self.imgs = imgs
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

    def empty(self):
        """
        Remove all particles from the group
        """

        self.members.clear()


class Particle(object):
    def __init__(self, group, pos, motion, decay, start_frame, color=None, colorkey=None, physics=False):
        self.group = group

        self.pos = list(pos)
        self.motion = motion
        self.decay = decay
        self.color = color
        self.colorkey = colorkey
        self.frame = start_frame
        self.physics = physics
        self.orig_motion = self.motion
        self.temp_motion = [0, 0]
        self.time_left = len(self.group.imgs) + 1 - self.frame
        self.render = True

    def draw(self, surf, offset):
        if self.render:
            pos = (self.pos[0] - offset[0], self.pos[1] - offset[1])

            if self.color is None:
                blit_center(surf, self.group.imgs[int(self.frame)], pos)
            else:
                blit_center(surf, swap_color(self.group.imgs[int(self.frame)], (255, 255, 255), self.color, self.colorkey), pos)

    def update(self, dt):
        self.frame += self.decay * dt
        self.time_left = len(self.group.imgs) + 1 - self.frame

        running = True
        self.render = True
        if self.frame >= len(self.group.imgs):
            self.render = False
            if self.frame >= len(self.group.imgs) + 1:
                running = False
        if not self.physics:
            self.pos[0] += (self.temp_motion[0] + self.motion[0]) * dt
            self.pos[1] += (self.temp_motion[1] + self.motion[1]) * dt
        self.temp_motion = [0, 0]

        return running
