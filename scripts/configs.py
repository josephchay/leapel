import json

from core.utils.helpers import tone_color, hex2rgb

with open('configs/settings.json') as f:
    settings = json.load(f)

WINDOW_SIZE = (settings['size']['window']['width'], settings['size']['window']['height'])
DISPLAY_SIZE = (settings['size']['display']['main']['width'], settings['size']['display']['main']['height'])
SCRIPTSCENE_DISPLAY_SIZE = (settings['size']['display']['scriptscene']['width'], settings['size']['display']['scriptscene']['height'])
RENDER_SCALE_SIZE = (WINDOW_SIZE[0] / DISPLAY_SIZE[0], WINDOW_SIZE[1] / DISPLAY_SIZE[1])
DISPLAY_CUT_SIZE = [DISPLAY_SIZE[0] - SCRIPTSCENE_DISPLAY_SIZE[0], DISPLAY_SIZE[1] - SCRIPTSCENE_DISPLAY_SIZE[1]]

ASSETS_BASE_PATH = settings['assets']['path']
ASSETS_PARTICLE_COLORKEY = (0, 0, 0)

FONT_COLOR = hex2rgb(settings['font']['color'])

ENGINE_FPS = settings['game']['engine']['fps']

BG_COLOR = hex2rgb(settings['game']['doodad']['background']['color'])
PLATFORM_COLOR = hex2rgb(settings['game']['platform']['color'])
PLATFORM_TONED_COLOR = tone_color(PLATFORM_COLOR, -80)
PLATFORM_WIDTH = settings['game']['platform']['width']
PLATFORM_GUIDE_COLOR = hex2rgb(settings['game']['platform']['guide']['color'])
PLATFORM_GUIDE_WIDTH = settings['game']['platform']['guide']['width']
METEOR_COLOR = hex2rgb(settings['game']['meteor']['color'])
METEOR_TRAIL_COLOR = tone_color(METEOR_COLOR, -60)
METEOR_SPEED = settings['game']['meteor']['speed']
METEOR_BOUNCE = settings['game']['meteor']['bounce']
METEOR_KNOCKSIDE_SPEED = settings['game']['meteor']['knockside_speed']
LASER_COLOR = hex2rgb(settings['game']['laser']['color'])
LASER_WIDTH = settings['game']['laser']['width']

BG_SQUARE_COLOR = tone_color(BG_COLOR, 40)
