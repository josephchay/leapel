import os
import math
import pygame


def clip(surf, x, y, x_size, y_size):
    handle_surf = surf.copy()
    clip_r = pygame.Rect(x, y, x_size, y_size)
    handle_surf.set_clip(clip_r)
    image = surf.subsurface(handle_surf.get_clip())

    return image.copy()


def rect_corners(points):
    point_1 = points[0]
    point_2 = points[1]
    out_1 = [min(point_1[0], point_2[0]), min(point_1[1], point_2[1])]
    out_2 = [max(point_1[0], point_2[0]), max(point_1[1], point_2[1])]
    return [out_1, out_2]


def corner_rect(points):
    points = rect_corners(points)
    r = pygame.Rect(points[0][0], points[0][1], points[1][0] - points[0][0], points[1][1] - points[0][1])
    return r


def alpha_line(surf, color, p1, p2, width=1):
    alpha = color[3]
    bounding_rect = corner_rect([p1, p2])
    temp_surf = pygame.Surface((bounding_rect.size[0] + 1, bounding_rect.size[1] + 1))
    bounding_corners = rect_corners([p1, p2])
    pygame.draw.line(temp_surf, color, [p1[0] - bounding_corners[0][0], p1[1] - bounding_corners[0][1]], [p2[0] - bounding_corners[0][0], p2[1] - bounding_corners[0][1]], width)
    temp_surf.set_alpha(alpha)
    surf.blit(temp_surf, bounding_corners[0])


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


def tone_color(color, tone, opac_tone=0):
    """
    Tone a color (including transparency) darker or lighter based on the given tone.

    :param color: The original color. It can be either in the format (R, G, B) or (R, G, B, A) or a hex string.
    :param tone: A value indicating the tone adjustment. Use positive values for lighter and negative values for darker.
    :param opac_tone: Positive value for more opaque and negative value for more transparent.
    :return: The toned color in the format (R, G, B) or (R, G, B, A).
    """

    if isinstance(color, str):
        color = hex2rgb(color)
    elif not isinstance(color, tuple) or len(color) not in (3, 4):
        raise ValueError("Invalid color format")

    r, g, b = tuple(min(255, max(0, c + tone)) for c in color[0:3])
    a = max(0, min(255, int(color[3] + opac_tone))) if len(color) == 4 else max(0, min(255, int(255 + opac_tone)))

    return r, g, b, a


def hex2rgb(clr):
    """
    Convert a hex color string to RGBA format.

    :param clr: The hex color string (e.g., "#RRGGBB" or "#RRGGBBAA").
    :return: The corresponding RGBA tuple.
    """

    clr = clr.lstrip('#')
    if len(clr) in (6, 8):
        r = int(clr[0:2], 16)
        g = int(clr[2:4], 16)
        b = int(clr[4:6], 16)
        if len(clr) == 8:
            a = int(clr[6:8], 16)
            return r, g, b, a
        else:
            return r, g, b
    else:
        raise ValueError("Invalid hex color format")


def rgb2hex(clr):
    """
    Convert an RGBA color tuple to hex format.

    :param clr: The RGBA color tuple.
    :return: The corresponding hex color string.
    """
    if len(clr) in (3, 4):
        r, g, b = clr[0:3]
        a = clr[3] if len(clr) == 4 else 255
        return "#{:02X}{:02X}{:02X}{:02X}".format(r, g, b, a)
    else:
        raise ValueError("Invalid RGBA color format")


def normalize(num, amt) -> float:
    if num > amt:
        num -= amt
    elif num < -amt:
        num += amt
    else:
        num = 0

    return num


def advance(pos, angle, amt):
    new_pos = pos.copy()
    new_pos[0] += math.cos(math.radians(angle)) * amt
    new_pos[1] += math.sin(math.radians(angle)) * amt

    return new_pos


def euclid_dist(point):
    return math.sqrt(point[0] ** 2 + point[1] ** 2)
