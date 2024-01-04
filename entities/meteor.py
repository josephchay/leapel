import pygame


class Meteor:
    def __init__(self, pos, speed, bounce, velocity=(0, 0), gravity=0.5, terminal_velocity=1, bounce_strength=1):
        self.pos = pos
        self.speed = speed
        self.bounce = bounce
        self.velocity = list(velocity)
        self.gravity = gravity
        self.terminal_velocity = terminal_velocity
        self.bounce_strength = bounce_strength
        self.bounce_cooldown = 0

        self.points_traveled = []
