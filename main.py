import random
import sys
import pygame
from pygame.locals import *

from scripts.configs import *
from game import Game
from core.effects import GFX, FXManager


class Main:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption('Leapel')

        self.clock = pygame.time.Clock()
        self.screen = pygame.display.set_mode(WINDOW_SIZE, 0, 32)

        # the gameplay will be in scriptscene style
        self.display = pygame.Surface(SCRIPTSCENE_DISPLAY_SIZE)
        self.gui_display = pygame.Surface(SCRIPTSCENE_DISPLAY_SIZE)
        self.gui_display.set_colorkey((0, 0, 0))
        self.offset_display = False

        self.black_surf = None

        self.imagery = GFX(ASSETS_BASE_PATH)
        self.fx = FXManager(self, ASSETS_BASE_PATH)

        self.transition = 40

        self.game = Game(self)

    def run(self):
        while True:
            self.display.fill(BG_COLOR)
            self.gui_display.fill((0, 0, 0))

            self._render_transition()

            mouse_pos = self.mouse_pos()

            self.game.render(mouse_pos)

            for event in pygame.event.get():
                if event.type == QUIT or (event.type == KEYDOWN and event.key == K_ESCAPE):
                    pygame.quit()
                    sys.exit()

                self.game.handle_events(event, mouse_pos)

            self._render_displays()
            pygame.display.update()
            self.clock.tick(ENGINE_FPS)

    def _render_displays(self):
        display_background = self.display.copy()
        display_background.set_alpha(20)  # bg opacity
        self.black_surf = pygame.Surface(self.screen.get_size())
        self.black_surf.fill(BG_COLOR)
        self.black_surf.set_alpha(80)  # blur

        display_size = self.display.get_size()

        self.display.set_colorkey(BG_COLOR)
        self.screen.blit(pygame.transform.scale(display_background, (display_size[0] * RENDER_SCALE_SIZE[0] + DISPLAY_CUT_SIZE[0], display_size[1] * RENDER_SCALE_SIZE[1] + DISPLAY_CUT_SIZE[0])),(DISPLAY_CUT_SIZE[0] - 40, DISPLAY_CUT_SIZE[1] - 20))
        self.screen.blit(self.black_surf, (0, 0))

        offset = [0, 0]
        if self.offset_display:
            offset = [random.randint(0, 20) - 10, random.randint(0, 20) - 10]

        self.screen.blit(pygame.transform.scale(self.display, (display_size[0] * RENDER_SCALE_SIZE[0], display_size[1] * RENDER_SCALE_SIZE[1])), (DISPLAY_CUT_SIZE[0] + offset[0], DISPLAY_CUT_SIZE[1] + offset[1]))
        self.screen.blit(pygame.transform.scale(self.gui_display, (display_size[0] * RENDER_SCALE_SIZE[0], display_size[1] * RENDER_SCALE_SIZE[1])), DISPLAY_CUT_SIZE)

        self._render_scriptscene_cuts()

    def _render_transition(self):
        if self.transition > 0:
            self.transition -= 1

    def _render_scriptscene_cuts(self) -> None:
        """
        Render the black cuts on the side of the scriptscene display

        :return: None
        """

        color = (0, 0, 0)

        border_box = pygame.Rect(0, 0, DISPLAY_CUT_SIZE[0], WINDOW_SIZE[1])
        pygame.draw.rect(self.screen, color, border_box)
        border_box.x = WINDOW_SIZE[0] - DISPLAY_CUT_SIZE[0]
        pygame.draw.rect(self.screen, color, border_box)

        if self.transition:
            self.black_surf = pygame.Surface(self.screen.get_size())
            self.black_surf.set_alpha(255 * self.transition / 40)
            self.screen.blit(self.black_surf, (0, 0))

    def mouse_pos(self):
        pos = pygame.mouse.get_pos()
        pos = (pos[0] - DISPLAY_CUT_SIZE[0], pos[1] - DISPLAY_CUT_SIZE[1])
        return pos[0] // RENDER_SCALE_SIZE[0], pos[1] // RENDER_SCALE_SIZE[1]


if __name__ == '__main__':
    Main().run()
