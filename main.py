import sys
import pygame
from pygame.locals import *

from scripts.configs import *
from game import Game


class Main:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Leapel')

        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), 0, 32)
        self.display = pygame.Surface((WINDOW_WIDTH / RENDER_SCALE_WIDTH, WINDOW_HEIGHT / RENDER_SCALE_HEIGHT))

        self.game = Game(self)

    def run(self):
        while True:
            self.display.fill(BACKGROUND_COLOR)

            mouse_pos = self.mouse_pos()

            self.game.render(mouse_pos)

            for event in pygame.event.get():
                if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                    pygame.quit()
                    sys.exit()

                self.game.handle_events(event, mouse_pos)

            self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0, 0))
            pygame.display.update()
            self.clock.tick(ENGINE_FPS)

    def mouse_pos(self):
        pos = pygame.mouse.get_pos()
        return pos[0] // RENDER_SCALE_WIDTH, pos[1] // RENDER_SCALE_HEIGHT


if __name__ == '__main__':
    Main().run()
