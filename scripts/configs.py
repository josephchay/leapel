import json

from core.utils.helpers import tone_color

with open('configs/settings.json') as f:
    settings = json.load(f)

WINDOW_SIZE = (settings['size']['window']['width'], settings['size']['window']['height'])
DISPLAY_SIZE = (settings['size']['display']['width'], settings['size']['display']['height'])
RENDER_SCALE_SIZE = (WINDOW_SIZE[0] / DISPLAY_SIZE[0], WINDOW_SIZE[1] / DISPLAY_SIZE[1])

ASSETS_BASE_PATH = settings['assets']['path']
ASSETS_PARTICLE_COLORKEY = (0, 0, 0)

FONT_COLOR = settings['font']['color']

ENGINE_FPS = settings['game']['engine']['fps']

BACKGROUND_COLOR = settings['game']['doodad']['background']['color']
PLATFORM_COLOR = settings['game']['platform']['color']
PLATFORM_WIDTH = settings['game']['platform']['width']
PLATFORM_GUIDE_COLOR = settings['game']['platform']['guide']['color']
PLATFORM_GUIDE_WIDTH = settings['game']['platform']['guide']['width']
METEOR_COLOR = settings['game']['meteor']['color']
METEOR_TRAIL_COLOR = tone_color(METEOR_COLOR, -60)
METEOR_SPEED = settings['game']['meteor']['speed']
METEOR_BOUNCE = settings['game']['meteor']['bounce']
