import sys
import pygame
from pygame.locals import *

from settings import *


class Main:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Leapel')

        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), 0, 32)

    def run(self):
        self.screen.fill(BACKGROUND_COLOR)

        while True:
            for event in pygame.event.get():
                if event.type == QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == KEYDOWN:
                    if event.key == K_ESCAPE:
                        pygame.quit()
                        sys.exit()

            pygame.display.update()
            self.clock.tick(FPS)


if __name__ == '__main__':
    Main().run()
