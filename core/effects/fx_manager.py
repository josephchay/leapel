from core.effects.graphics.gfx import GFX
from core.effects.animations.vfx import VFX
from core.effects.audio.sfx import SFX


class FXManager:
    def __init__(self, main, base_path):
        """
        Centralized point to manage all the assets of the game

        :param main: The main instance
        :param base_path: The base path to the images folder
        """

        self.main = main
        self.base_path = base_path

        self.managers = {
            'gfx': GFX(self.base_path),
            'vfx': VFX(self.base_path),
            'sfx': SFX(self.base_path)
        }

    def __getitem__(self, item) -> GFX | VFX | SFX:
        """
        Get the asset manager of the specified type

        :param item: The type of asset manager to get
        :return: The asset manager
        :rtype: GFX | VFX | SFX
        """

        return self.managers[item]
