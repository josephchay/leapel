import os
import math
import pygame


def clip(surf, x, y, x_size, y_size):
    handle_surf = surf.copy()
    clip_r = pygame.Rect(x, y, x_size, y_size)
    handle_surf.set_clip(clip_r)
    image = surf.subsurface(handle_surf.get_clip())

    return image.copy()


def isf_img(path: str) -> bool:
    """
    Checks if the file is an image

    :param path: The path to the image file
    :return: bool
    """

    return os.path.isfile(path) and path.endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif', 'tiff'))


def natsort(l: list) -> list:
    """
    Sort a list of strings in natural order

    :param l: The list to sort
    :return: The sorted list
    """

    l2 = []
    for obj in l:
        l2.append(int(obj[:-4]))
    l2.sort()
    l3 = []
    for obj in l2:
        l3.append(str(obj) + '.png')
    return l3


def blit_center(surf, surf2, pos):
    x = int(surf2.get_width() / 2)
    y = int(surf2.get_height() / 2)
    surf.blit(surf2, (pos[0] - x, pos[1] - y))


def swap_color(img, old, new, colorkey=None):
    img.set_colorkey(old)
    surf = img.copy()
    surf.fill(new)
    surf.blit(img, (0, 0))
    if colorkey is not None:
        surf.set_colorkey(colorkey)

    return surf


def tone_color(color, tone, transparency_tone=0):
    """
    Tone a color (including transparency) darker or lighter based on the given tone.

    :param color: The original color. It can be either in the format (R, G, B) or (R, G, B, A) or a hex string.
    :param tone: A value indicating the tone adjustment. Use positive values for lighter and negative values for darker.
    :param transparency_tone: A value indicating the transparency adjustment.
                              Use positive values for more transparency and negative values for less transparency.
    :return: The toned color in the format (R, G, B) or (R, G, B, A).
    """

    if isinstance(color, str):
        color = hex2rgb(color)
    elif not isinstance(color, tuple) or len(color) not in (3, 4):
        raise ValueError("Invalid color format")

    r, g, b = tuple(min(255, max(0, c + tone)) for c in color[0:3])
    a = max(0, min(255, int(color[3] + transparency_tone))) if len(color) == 4 else max(0, min(255, int(255 + transparency_tone)))

    return r, g, b, a


def hex2rgb(hex_color):
    """
    Convert a hex color string to RGBA format.

    :param hex_color: The hex color string (e.g., "#RRGGBB" or "#RRGGBBAA").
    :return: The corresponding RGBA tuple.
    """

    hex_color = hex_color.lstrip('#')
    if len(hex_color) in (6, 8):
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
        if len(hex_color) == 8:
            a = int(hex_color[6:8], 16)
            return r, g, b, a
        else:
            return r, g, b
    else:
        raise ValueError("Invalid hex color format")


def rgb2hex(rgba_color):
    """
    Convert an RGBA color tuple to hex format.

    :param rgba_color: The RGBA color tuple.
    :return: The corresponding hex color string.
    """
    if len(rgba_color) in (3, 4):
        r, g, b = rgba_color[0:3]
        a = rgba_color[3] if len(rgba_color) == 4 else 255
        return "#{:02X}{:02X}{:02X}{:02X}".format(r, g, b, a)
    else:
        raise ValueError("Invalid RGBA color format")


def normalize(num, amount) -> float:
    if num > amount:
        num -= amount
    elif num < -amount:
        num += amount
    else:
        num = 0

    return num


def euclid_dist(point):
    return math.sqrt(point[0] ** 2 + point[1] ** 2)
