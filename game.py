import math
import os
import random

import pygame
from pygame.locals import *

from core import Particle, ParticleGroup, Font
from core.locals import *
from core.utils.helpers import normalize, euclid_dist
from scripts.configs import *
import scripts.lines as lines
import scripts.angles as angles
from entities import *


class Game:
    def __init__(self, main):
        self.display = main.display
        self.fx = main.fx

        # camera
        self.scroll = [0, 0]

        # line platform
        self.platforms = PlatformGroup([Platform([[0, self.display.get_height() - 1], [self.display.get_width(), self.display.get_height() - 1]], PLATFORM_COLOR, PLATFORM_WIDTH)])
        self.last_point = [self.display.get_width() // 2, self.display.get_height()]

        # particles
        self.fx['gfx'].loaddir('particles', colorkey=ASSETS_PARTICLE_COLORKEY, sort=SORT_NATURAL)
        self.particle_imgs = self.fx['gfx'].get_group('particles', grab=GFX_GRAB_GROUP_LIST_KEYED)

        # meteor
        self.meteor = Meteor([self.display.get_width() // 2, self.display.get_height() // 2], METEOR_SPEED, METEOR_BOUNCE)
        self.meteor_particles = ParticleGroup(self.particle_imgs['particles'])

        # score
        self.score = 0
        self.font = Font(ASSETS_BASE_PATH + 'fonts/font.png', FONT_COLOR)

    def handle_events(self, event, mouse_pos):
        if event.type == MOUSEBUTTONDOWN:
            if event.button == 1:
                pos = [mouse_pos[0] + self.scroll[0], mouse_pos[1] + self.scroll[1]]
                line = [self.last_point, pos]
                line.sort()
                self.platforms.add(Platform(line, PLATFORM_COLOR, PLATFORM_WIDTH))
                self.last_point = pos

    def render(self, mouse_pos):
        if self.meteor.pos[1] - DISPLAY_SIZE[1] / 2 < self.scroll[1]:
            self.scroll[1] += (self.meteor.pos[1] - DISPLAY_SIZE[1] / 2 - self.scroll[1]) / 10

        self._render_platforms(mouse_pos)
        self._render_particles()
        self.score = max(self.score, -(self.meteor.pos[1] - DISPLAY_SIZE[1] // 2))
        self.font.render(self.display, 'Score: ' + str(int(self.score)), (10, 10))

    def _render_platforms(self, mouse_pos):
        pygame.draw.line(self.display, PLATFORM_GUIDE_COLOR, [self.last_point[0] - self.scroll[0], self.last_point[1] - self.scroll[1]], mouse_pos, PLATFORM_GUIDE_WIDTH)

        contrail = self.meteor.points_traveled[-50:]
        if len(contrail) > 2:
            contrail = [[v[0], v[1] - self.scroll[1]] for v in contrail]
            pygame.draw.lines(self.display, METEOR_TRAIL_COLOR, False, contrail)

        for platform in self.platforms:
            start = [platform[0][0] - self.scroll[0], platform[0][1] - self.scroll[1]]
            end = [platform[1][0] - self.scroll[0], platform[1][1] - self.scroll[1]]
            pygame.draw.line(self.display, PLATFORM_COLOR, start, end, PLATFORM_WIDTH)

    def _render_particles(self):
        self.meteor_particles.add(Particle(self.meteor_particles, self.meteor.pos, [random.randint(0, 20) / 40 - 0.25, random.randint(0, 10) / 15 - 1], 0.1, random.randint(0, 30) / 10, METEOR_COLOR, colorkey=ASSETS_PARTICLE_COLORKEY))
        platform_locations = self.platforms.check_sides(self.meteor.pos)

        start_pos = self.meteor.pos.copy()

        self.meteor.velocity[1] = min(self.meteor.speed, self.meteor.velocity[1] + 0.05)
        self.meteor.pos[0] += self.meteor.velocity[0]
        self.meteor.pos[1] += self.meteor.velocity[1]
        self.meteor.velocity[1] = normalize(self.meteor.velocity[1], 0.02)

        self.meteor.points_traveled.append(self.meteor.pos.copy())

        platform_locations_post = self.platforms.check_sides(self.meteor.pos)
        for i, side in enumerate(platform_locations):
            if self.platforms.sign(side) != self.platforms.sign(platform_locations_post[i]):
                if self.platforms.sign(side) == -1:
                    if lines.intersect([start_pos, self.meteor.pos], self.platforms[i]):
                        angle = math.atan2(self.platforms[i][1][1] - self.platforms[i][0][1], self.platforms[i][1][0] - self.platforms[i][0][0])
                        normal = angle - math.pi * 0.5
                        bounce_angle = math.radians(angles.mirror(math.degrees(math.atan2(-self.meteor.velocity[1], -self.meteor.velocity[0])), math.degrees(normal)) % 360)
                        self.meteor.velocity[0] = math.cos(bounce_angle) * (euclid_dist(self.meteor.velocity) + 1)
                        self.meteor.velocity[1] = math.sin(bounce_angle) * (euclid_dist(self.meteor.velocity) + 1)
                        self.meteor.velocity[1] -= 2

        for i, particle in sorted(enumerate(self.meteor_particles), reverse=True):
            alive = particle.update(1)
            if not alive:
                self.meteor_particles.pop(i)
            else:
                particle.draw(self.display, self.scroll)
