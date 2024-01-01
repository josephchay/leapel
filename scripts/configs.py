import json

with open('configs/settings.json') as f:
    settings = json.load(f)

WINDOW_WIDTH = settings['size']['window']['width']
WINDOW_HEIGHT = settings['size']['window']['height']
DISPLAY_WIDTH = settings['size']['display']['width']
DISPLAY_HEIGHT = settings['size']['display']['height']
RENDER_SCALE_WIDTH = WINDOW_WIDTH / DISPLAY_WIDTH
RENDER_SCALE_HEIGHT = WINDOW_HEIGHT / DISPLAY_HEIGHT

ENGINE_FPS = settings['game']['engine']['fps']
BACKGROUND_COLOR = settings['game']['doodad']['background']['color']
PLATFORM_COLOR = settings['game']['platform']['color']
PLATFORM_WIDTH = settings['game']['platform']['width']
PLATFORM_GUIDE_COLOR = settings['game']['platform']['guide']['color']
PLATFORM_GUIDE_WIDTH = settings['game']['platform']['guide']['width']
