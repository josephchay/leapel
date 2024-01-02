class Point:
    def __init__(self, pos):
        self.x = pos[0]
        self.y = pos[1]


def on_segment(p, q, r) -> bool:
    """
    Check if point q lies on the line segment formed by points pr

    :param p: The first point
    :param q: The point to check
    :param r: The second point
    :return: True if q lies on pr, False otherwise
    """

    return (q.x <= max(p.x, r.x)) and (q.x >= min(p.x, r.x)) and (q.y <= max(p.y, r.y)) and (q.y >= min(p.y, r.y))


def orientation(p, q, r) -> int:
    """
    Find the orientation of the ordered triplet (p, q, r)

    :param p: The first point
    :param q: The point to check
    :param r: The second point
    :return: 0 if p, q, and r are colinear, 1 if clockwise, 2 if counterclockwise
    """

    val = (float(q.y - p.y) * (r.x - q.x)) - (float(q.x - p.x) * (r.y - q.y))
    if val > 0:
        return 1
    elif val < 0:
        return 2
    return 0


def intersect(line1, line2) -> bool:
    """
    Check if two line segments, represented by line1 and line2, intersect with each other

    :param line1: The first line segment
    :param line2: The second line segment
    :return: True if the line segments are collinear and overlap, False otherwise
    """

    p1 = Point(line1[0])
    q1 = Point(line1[1])
    p2 = Point(line2[0])
    q2 = Point(line2[1])
    o1 = orientation(p1, q1, p2)
    o2 = orientation(p1, q1, q2)
    o3 = orientation(p2, q2, p1)
    o4 = orientation(p2, q2, q1)

    if (o1 != o2) and (o3 != o4):
        return True

    if (o1 == 0) and on_segment(p1, p2, q1):
        return True

    if (o2 == 0) and on_segment(p1, q2, q1):
        return True

    if (o3 == 0) and on_segment(p2, p1, q2):
        return True

    if (o4 == 0) and on_segment(p2, q1, q2):
        return True

    return False
