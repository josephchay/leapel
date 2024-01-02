import os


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


def swap_color(img, old, new, colorkey):
    img.set_colorkey(old)
    surf = img.copy()
    surf.fill(new)
    surf.blit(img, (0, 0))
    surf.set_colorkey(colorkey)

    return surf
