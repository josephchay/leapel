import pygame
from pygame.locals import *

from scripts.configs import *


class Game:
    def __init__(self, main):
        self.display = main.display

        # line platform
        self.platforms = []
        self.last_point = [self.display.get_width() // 2, self.display.get_height()]

        # camera
        self.scroll = [0, 0]

    def handle_events(self, event, mouse_pos):
        if event.type == MOUSEBUTTONDOWN:
            if event.button == 1:
                self.platforms.append([self.last_point, (mouse_pos[0] + self.scroll[0], mouse_pos[1] + self.scroll[1])])
                self.last_point = mouse_pos[0] + self.scroll[0], mouse_pos[1] + self.scroll[1]

    def render(self):
        self._render_platforms()

    def _render_platforms(self):
        for platform in self.platforms:
            start = [platform[0][0] - self.scroll[0], platform[0][1] - self.scroll[1]]
            end = [platform[1][0] - self.scroll[0], platform[1][1] - self.scroll[1]]
            pygame.draw.line(self.display, PLATFORM_COLOR, start, end, PLATFORM_WIDTH)
