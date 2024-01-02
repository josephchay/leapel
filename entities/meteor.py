import pygame


class Meteor:
    def __init__(self, pos, speed, bounce, velocity=(0, 0)):
        self.pos = pos
        self.speed = speed
        self.bounce = bounce
        self.velocity = list(velocity)

        self.points_traveled = []
