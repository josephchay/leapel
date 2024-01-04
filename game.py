import math
import random

import pygame
from pygame.locals import *

import scripts.angles as angles
import scripts.lines as lines
from core.effects.animations import *
from core.effects.graphics import Font
from core.locals import *
from core.utils.helpers import normalize, euclid_dist, alpha_line, advance
from entities import *
from scripts.configs import *


class Game:
    def __init__(self, main):
        self.main = main
        self.display = main.display
        self.offset_display = main.offset_display
        self.gui_display = main.gui_display
        self.transition = main.transition

        self.fx = main.fx

        self.display_size = self.display.get_size()

        self.playing = True

        # camera
        self.cam = [0, 0]
        self.bg_squares = SquareGroup()
        self.screen_shake = 0

        # particles
        self.fx['gfx'].loaddir('particles', colorkey=ASSETS_PARTICLE_COLORKEY, sort=SORT_NATURAL)
        self.particle_imgs = self.fx['gfx'].get_group('particles', grab=GFX_GRAB_GROUP_LIST_KEYED)

        # platform
        self.platform_color = PLATFORM_COLOR
        self.platforms = PlatformGroup([Platform([0, self.display_size[1] - 1], [self.display_size[0], self.display_size[1] - 1], self.platform_color, PLATFORM_WIDTH)])
        self.last_point = [self.display_size[0] // 2, self.display_size[1]]
        self.platform_sparks = SparkGroup()
        self.platform_circles = CircleGroup()
        self.last_place = 50

        # meteor
        self.meteor = Meteor([self.display_size[0] // 2, self.display_size[1] // 2], METEOR_SPEED, METEOR_BOUNCE)
        self.meteor_particles = ParticleGroup(self.particle_imgs['particles'])
        self.meteor_sparks = SparkGroup()

        # laser
        self.lasers = LaserGroup()
        self.laser_charges = []  # group of lines
        self.laser_particles = ParticleGroup(self.particle_imgs['particles'])
        self.laser_sparks = SparkGroup()

        # score
        self.font = Font(ASSETS_BASE_PATH + 'fonts/font.png', FONT_COLOR)
        self.font_bg = Font(ASSETS_BASE_PATH + 'fonts/font.png', BG_COLOR)
        self.score = 0
        self.score_pos = [-120, 0]
        self.epilogue_score_pos = [0, -220]
        self.epilogue_restart_pos = [0, -220]

    def handle_events(self, event, mouse_pos):
        if event.type == MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.playing:
                    pos = [mouse_pos[0] + self.cam[0], mouse_pos[1] + self.cam[1]]
                    line = [self.last_point, pos]
                    line.sort()
                    self.platforms.add(Platform(line[0], line[1], self.platform_color, PLATFORM_WIDTH))
                    self.last_point = pos
                    self.platform_circles.add(Circle(pos, PLATFORM_WIDTH, [PLATFORM_WIDTH, 0.2], [3, 0.2], self.platform_color))
        if event.type == KEYDOWN:
            if event.key == K_r:
                if not self.playing:
                    self.reset()

    def render(self, mouse_pos):
        self._render_camera()
        self._render_bg_effects()
        self._render_lasers()
        self._render_meteor()
        self._render_platforms(mouse_pos)
        self._render_gui()

    def _render_camera(self):
        if self.screen_shake > 0:
            if not self.offset_display:
                self.offset_display = True
            self.screen_shake -= 1
        else:
            if self.offset_display:
                self.offset_display = False

        if self.playing:
            self.platform_color = PLATFORM_COLOR
            if self.meteor.pos[1] - self.display_size[1] / 2 < self.cam[1]:
                self.cam[1] += (self.meteor.pos[1] - self.display_size[1] / 2 - self.cam[1]) / 10
        else:
            self.platform_color = PLATFORM_TONED_COLOR
            self.cam[1] += (-self.cam[1]) / 100

            self.main.cut_scene()

    def _render_bg_effects(self):
        if random.randint(1, 60) == 1:
            self.bg_squares.add(Square([random.randint(0, self.display_size[0]), - 100 + self.cam[1]], random.randint(0, 359), random.randint(10, 30) / 20, random.randint(15, 40), random.randint(10, 30) / 500))
        for i, square in sorted(enumerate(self.bg_squares), reverse=True):  # pos, rot, speed, size, decay
            square.pos[1] += square.speed
            square.rotation += square.speed * square.decay
            square.size -= square.decay
            points = [
                advance(square.pos, math.degrees(square.rotation), square.size),
                advance(square.pos, math.degrees(square.rotation) + 90, square.size),
                advance(square.pos, math.degrees(square.rotation) + 180, square.size),
                advance(square.pos, math.degrees(square.rotation) + 270, square.size),
            ]
            points = [[v[0] - self.cam[0], v[1] - self.cam[1]] for v in points]
            if square.size < 1:
                self.bg_squares.pop(i)
            else:
                pygame.draw.polygon(self.display, BG_SQUARE_COLOR, points, 2)

    def _render_platforms(self, mouse_pos):
        if -self.cam[1] - self.last_place > 50:
            if random.randint(1, 3) <= 2:
                base = [random.randint(0, self.display_size[0]), self.cam[1] - 80]
                platform = Platform(base, [base[0] + random.randint(0, 200) - 100, base[1] + random.randint(0, 100) - 50], self.platform_color, PLATFORM_WIDTH)

                if euclid_dist((platform.end_pos[0] - platform.start_pos[0], platform.end_pos[1] - platform.start_pos[1])) > 30:
                    platform_list = [platform.start_pos, platform.end_pos]
                    platform_list.sort()
                    platform.start_pos = platform_list[0]
                    platform.end_pos = platform_list[1]
                    self.platforms.add(platform)
            self.last_place += 50

        for i, circle in sorted(enumerate(self.platform_circles), reverse=True):  # pos, radius, border, speed, color
            circle.radius += circle.speed[0]
            circle.border[0] -= circle.border[1]
            circle.speed[0] -= circle.speed[1]
            if circle.border[0] < 1:
                self.platform_circles.remove(circle)
            else:
                pygame.draw.circle(self.display, circle.color, [int(circle.pos[0] - self.cam[0]), int(circle.pos[1] - self.cam[1])], int(circle.radius), int(circle.border[0]))

        self._render_sparks(self.platform_sparks, self.platform_color)

        if self.playing:
            pygame.draw.line(self.display, PLATFORM_GUIDE_COLOR, [self.last_point[0], self.last_point[1] - self.cam[1]], mouse_pos)

        for platform in self.platforms:
            if min(platform.start_pos[1], platform.end_pos[1]) < self.cam[1] + self.display_size[1] + 20 and max(platform.start_pos[1], platform.end_pos[1]) > self.cam[1] - 20:
                start = [platform.start_pos[0] - self.cam[0], platform.start_pos[1] - self.cam[1]]
                end = [platform.end_pos[0] - self.cam[0], platform.end_pos[1] - self.cam[1]]
                pygame.draw.line(self.display, self.platform_color, start, end, PLATFORM_WIDTH)
                pygame.draw.circle(self.display, self.platform_color, start, 6, PLATFORM_WIDTH // 2)
                pygame.draw.circle(self.display, self.platform_color, end, 6, PLATFORM_WIDTH // 2)

                if random.randint(0, 20) == 0:
                    color = random.randint(150, 220)
                    self.platform_sparks.add(Spark(random.choice([platform.start_pos, platform.end_pos]), random.randint(0, 359), random.randint(7, 10) / 10, 5 * random.randint(5, 10) / 10, (color, color, color)))

    def _render_meteor(self):
        self.meteor.gravity = 0.05 + self.score / 30000
        self.meteor.terminal_velocity = 1 + self.score / 3000
        self.meteor.bounce_strength = 1 + self.score / 30000

        contrail = self.meteor.points_traveled[-50:]
        if len(contrail) > 2:
            contrail = [[v[0], v[1] - self.cam[1]] for v in contrail]
            pygame.draw.lines(self.display, METEOR_TRAIL_COLOR, False, contrail)

        self._render_sparks(self.meteor_sparks, self.platform_color)

        self.meteor_particles.add(Particle(self.meteor_particles, self.meteor.pos, [random.randint(0, 20) / 40 - 0.25, random.randint(0, 10) / 15 - 1], 0.1, random.randint(0, 30) / 10, METEOR_COLOR, colorkey=ASSETS_PARTICLE_COLORKEY))
        platform_locations = self.platforms.check_sides(self.meteor.pos)

        start_pos = self.meteor.pos.copy()

        self.meteor.velocity[1] = min(self.meteor.terminal_velocity, self.meteor.velocity[1] + self.meteor.gravity)
        self.meteor.pos[0] += self.meteor.velocity[0]
        self.meteor.pos[1] += self.meteor.velocity[1]
        self.meteor.velocity[1] = normalize(self.meteor.velocity[1], 0.02)

        self.meteor.points_traveled.append(self.meteor.pos.copy())

        if self.meteor.bounce_cooldown > 0:
            self.meteor.bounce_cooldown -= 1

        platform_locations_post = self.platforms.check_sides(self.meteor.pos)
        for i, side in enumerate(platform_locations):
            if self.platforms.sign(side) != self.platforms.sign(platform_locations_post[i]):
                if self.platforms.sign(side) == -1:
                    if lines.intersect([start_pos, self.meteor.pos], [self.platforms[i].start_pos, self.platforms[i].end_pos]):
                        if self.display_size[0] > self.meteor.pos[0] > 0:
                            if self.meteor.bounce_cooldown == 0:
                                angle = math.atan2(self.platforms[i].end_pos[1] - self.platforms[i].start_pos[1], self.platforms[i].end_pos[0] - self.platforms[i].start_pos[0])
                                normal = angle - math.pi * 0.5
                                bounce_angle = math.radians(angles.mirror(math.degrees(math.atan2(-self.meteor.velocity[1], -self.meteor.velocity[0])), math.degrees(normal)) % 360)
                                self.meteor.velocity[0] = math.cos(bounce_angle) * (euclid_dist(self.meteor.velocity) + 1) * self.meteor.bounce_strength
                                self.meteor.velocity[1] = math.sin(bounce_angle) * (euclid_dist(self.meteor.velocity) + 1) * self.meteor.bounce_strength
                                self.meteor.velocity[1] -= 2 * self.meteor.bounce_strength

                                for j in range(random.randint(4, 6)):
                                    spark_angle = math.degrees(normal) + random.randint(0, 180) - 90
                                    self.meteor_sparks.add(Spark(self.meteor.pos.copy(), spark_angle, (euclid_dist(self.meteor.velocity) + 1) / 2 * random.randint(7, 10) / 10, (euclid_dist(self.meteor.velocity) + 1) * 2 * random.randint(5, 10) / 10))

                                self.meteor.bounce_cooldown = 3

        if self.meteor.pos[0] < 0 or self.meteor.pos[0] > self.display_size[0]:
            if self.playing:
                self.platform_circles.add(Circle(self.meteor.pos, PLATFORM_WIDTH + 2, [PLATFORM_WIDTH + 2, 0.1], [10, 0.1], METEOR_COLOR))
                self.platform_circles.add(Circle(self.meteor.pos, PLATFORM_WIDTH + 2, [PLATFORM_WIDTH + 2, 0.08], [8, 0.08], METEOR_COLOR))
                self.platform_circles.add(Circle(self.meteor.pos, PLATFORM_WIDTH + 2, [PLATFORM_WIDTH + 2, 0.06], [6, 0.06], METEOR_COLOR))
                self.screen_shake = 12
            self.playing = False

        for i, particle in sorted(enumerate(self.meteor_particles), reverse=True):
            alive = particle.update(1)
            if not alive:
                self.meteor_particles.pop(i)
            else:
                particle.draw(self.display, self.cam)

    def _render_lasers(self):
        self._render_sparks(self.laser_sparks, LASER_COLOR)

        for i, effect in sorted(enumerate(self.laser_charges), reverse=True):  # pos, targets, color, speed, dur
            if len(effect) == 5:
                effect.append(effect[4])

            effect[0][0][0] += (effect[1][0][0] - effect[0][0][0]) / effect[3]
            effect[0][0][1] += (effect[1][0][1] - effect[0][0][1]) / effect[3]
            effect[0][1][0] += (effect[1][1][0] - effect[0][1][0]) / effect[3]
            effect[0][1][1] += (effect[1][1][1] - effect[0][1][1]) / effect[3]
            effect[4] -= 1

            if effect[4] <= 0:
                self.laser_charges.pop(i)
            opacity = 255 * (effect[4] / effect[5])
            color = (effect[2][0], effect[2][1], effect[2][2], opacity)
            alpha_line(self.display, color, effect[0][0], effect[0][1], PLATFORM_WIDTH)

        if self.score > 300:
            if random.randint(1, 200 * (1 + len(self.lasers) * 2)) == 1:
                self.lasers.add(Laser([random.randint(0, self.display_size[0]), random.randint(90, 120)], 20))
        for i, laser in sorted(enumerate(self.lasers), reverse=True):
            left = laser.pos[0] - laser.pos[1] // 2
            if left < 0:
                left = 0
            right = laser.pos[0] + laser.pos[1] // 2
            if right > self.display_size[0]:
                right = self.display_size[0]
            pygame.draw.line(self.display, LASER_COLOR, (left, 0), (left, self.display_size[1]), LASER_WIDTH)
            pygame.draw.line(self.display, LASER_COLOR, (right, 0), (right, self.display_size[1]), LASER_WIDTH)

            center_line = [[laser.pos[0], 0], [laser.pos[0], self.display_size[1]]]
            if laser.speed % 6 == 0:
                self.laser_charges.append([[[left, 0], [left, self.display_size[1]]], center_line, LASER_COLOR, 20, 30])
                self.laser_charges.append([[[right, 0], [right, self.display_size[1]]], center_line, LASER_COLOR, 20, 30])
            laser.speed += 1

            if laser.speed > 180:
                self.lasers.remove(laser)
                if left < self.meteor.pos[0] < right:
                    if self.meteor.pos[0] > laser.pos[0]:
                        self.meteor.velocity[0] += METEOR_KNOCKSIDE_SPEED
                    else:
                        self.meteor.velocity[0] -= METEOR_KNOCKSIDE_SPEED

                    # effect when laser hits meteor
                    for j in range(30):
                        self.laser_sparks.add(Spark(self.meteor.pos, random.randint(0, 359), random.randint(7, 10) / 10 * 3, 9 * random.randint(5, 10) / 10, LASER_COLOR))
                        a = random.randint(0, 359)
                        s = random.randint(20, 50) / 10
                        particle_vel = [math.cos(math.radians(a)) * s, math.sin(math.radians(a)) * s]
                        self.laser_particles.add(Particle(self.laser_particles, self.meteor.pos, particle_vel, 0.1, random.randint(0, 20) / 10, LASER_COLOR, colorkey=ASSETS_PARTICLE_COLORKEY))
                        self.screen_shake = 12

                for j in range(300):
                    particle_pos = [0, 0]
                    if random.randint(1, 2) == 1:
                        particle_pos[0] = left
                        vel = [4 + random.randint(0, 20) / 10, random.randint(0, 10) / 10 - 3]
                    else:
                        particle_pos[0] = right
                        vel = [-(4 + random.randint(0, 20) / 10), random.randint(0, 10) / 10 - 3]
                    particle_pos[1] = random.randint(0, self.display_size[1] + 30) + self.cam[1] - 30

                    self.laser_particles.add(Particle(self.laser_particles, particle_pos, vel, 0.2, random.randint(0, 20) / 10, LASER_COLOR, colorkey=ASSETS_PARTICLE_COLORKEY))

        for i, particle in sorted(enumerate(self.laser_particles), reverse=True):
            alive = particle.update(1)
            if not alive:
                self.laser_particles.pop(i)
            else:
                particle.draw(self.display, self.cam)

    def _render_sparks(self, sparks, color):
        for i, spark in sorted(enumerate(sparks), reverse=True):  # pos, dir, scale, speed
            speed = spark.speed
            scale = spark.scale
            points = [
                advance(spark.pos, spark.direction, 2 * speed * scale),
                advance(spark.pos, spark.direction + 90, 0.3 * speed * scale),
                advance(spark.pos, spark.direction, -1 * speed * scale),
                advance(spark.pos, spark.direction - 90, 0.3 * speed * scale),
            ]
            points = [[v[0], v[1] - self.cam[1]] for v in points]
            if spark.color is not None:
                color = spark.color
            pygame.draw.polygon(self.display, color, points)
            spark.pos = advance(spark.pos, spark.direction, speed)
            spark.speed -= 0.5
            if spark.speed <= 0:
                sparks.pop(i)

    def _render_gui(self):
        score_str = str(int(self.score))
        shadow_offset = 2

        self.score = max(self.score, -(self.meteor.pos[1] - self.display_size[1] // 2))

        self.score_pos[1] = 10
        self.font_bg.render(self.gui_display, score_str, (self.score_pos[0], self.score_pos[1] + shadow_offset))
        self.font.render(self.gui_display, score_str, self.score_pos)

        self.epilogue_restart_pos[0] = self.display_size[0] // 2 - self.font.width('[R]estart') // 2
        self.font_bg.render(self.gui_display, '[R]estart', (self.epilogue_restart_pos[0], self.epilogue_restart_pos[1] + shadow_offset))
        self.font.render(self.gui_display, '[R]estart', self.epilogue_restart_pos)

        self.epilogue_score_pos[0] = self.display_size[0] // 2 - self.font.width(score_str) // 2
        self.font_bg.render(self.gui_display, score_str, (self.epilogue_score_pos[0], self.epilogue_score_pos[1] + shadow_offset))
        self.font.render(self.gui_display, score_str, self.epilogue_score_pos)

        # score and restart animation
        if self.playing:
            self.score_pos[0] += (10 - self.score_pos[0]) / 10
            self.epilogue_score_pos[1] += (-220 - self.epilogue_score_pos[1]) / 20
            self.epilogue_restart_pos[1] += (-206 - self.epilogue_restart_pos[1]) / 20
        else:
            self.score_pos[0] += (-120 - self.score_pos[0]) / 20
            self.epilogue_score_pos[1] += (200 - self.epilogue_score_pos[1]) / 20
            self.epilogue_restart_pos[1] += (214 - self.epilogue_restart_pos[1]) / 20

    def reset(self):
        self.bg_squares.empty()

        self.lasers.empty()
        self.laser_charges = []
        self.laser_particles.empty()
        self.laser_sparks.empty()
        self.meteor_particles.empty()
        self.meteor_sparks.empty()
        self.meteor.points_traveled = []
        self.meteor.pos = [self.display_size[0] // 2, self.display_size[1] // 2]
        self.meteor.velocity = [0, 0]
        self.platforms = PlatformGroup([Platform([0, self.display_size[1] - 1], [self.display_size[0], self.display_size[1] - 1], self.platform_color, PLATFORM_WIDTH)])
        self.platform_sparks.empty()
        self.platform_circles.empty()
        self.last_point = [self.display_size[0] // 2, self.display_size[1]]
        self.last_place = 50

        self.score = 0

        self.cam = [0, 0]
        self.main.transition = 40

        self.playing = True
