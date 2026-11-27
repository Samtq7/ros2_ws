import math

dragon_points = []

CYAN = (96, 245, 255)
PURPLE = (208, 128, 255)
GOLD = (255, 225, 107)
BLUE = (160, 170, 255)
PINK = (240, 144, 255)


def add_shape(points, color, width=3):
    r, g, b = color

    for index, (x, y) in enumerate(points):
        dragon_points.append(
            (x, y, index != 0, r, g, b, width)
        )


# SOL KANAT
add_shape([
    (4.8, 6.8),
    (3.6, 8.6),
    (1.2, 9.5),
    (1.9, 7.7),
    (1.3, 6.3),
    (2.6, 6.7),
    (3.1, 5.5),
    (4.5, 5.9),
    (4.8, 6.8)
], PURPLE)


# SAG KANAT
add_shape([
    (6.2, 6.8),
    (7.4, 8.6),
    (9.8, 9.5),
    (9.1, 7.7),
    (9.7, 6.3),
    (8.4, 6.7),
    (7.9, 5.5),
    (6.5, 5.9),
    (6.2, 6.8)
], PURPLE)


# KANAT DETAYLARI
add_shape([
    (1.2, 9.5),
    (3.6, 7.2),
    (4.8, 6.8),
    (2.6, 6.7)
], BLUE, 2)

add_shape([
    (3.1, 5.5),
    (3.6, 7.2)
], BLUE, 2)

add_shape([
    (9.8, 9.5),
    (7.4, 7.2),
    (6.2, 6.8),
    (8.4, 6.7)
], BLUE, 2)

add_shape([
    (7.9, 5.5),
    (7.4, 7.2)
], BLUE, 2)


# BAS, BOYNUZLAR, GOVDE VE KUYRUK
add_shape([
    (4.8, 7.2),
    (4.4, 8.0),
    (4.8, 8.5),
    (4.5, 9.6),
    (5.3, 8.8),
    (5.7, 8.8),
    (6.5, 9.6),
    (6.2, 8.5),
    (6.6, 8.0),
    (6.2, 7.2),
    (6.0, 6.8),
    (6.5, 5.8),
    (6.4, 4.8),
    (5.8, 4.0),
    (4.8, 3.6),
    (4.2, 2.8),
    (4.6, 2.0),
    (5.7, 1.8),
    (6.8, 2.2),
    (7.2, 3.1),
    (7.7, 2.5),
    (7.3, 1.6),
    (6.0, 1.0),
    (4.5, 1.1),
    (3.4, 2.0),
    (3.3, 3.0),
    (4.0, 4.1),
    (4.8, 4.7),
    (4.5, 5.8),
    (5.0, 6.8),
    (4.8, 7.2)
], CYAN, 4)


# SOL PENCE
add_shape([
    (4.6, 5.9),
    (3.9, 5.1),
    (3.3, 5.2),
    (3.7, 4.7),
    (4.3, 4.6),
    (4.8, 5.1)
], CYAN)


# SAG PENCE
add_shape([
    (6.4, 5.9),
    (7.1, 5.1),
    (7.7, 5.2),
    (7.3, 4.7),
    (6.7, 4.6),
    (6.3, 5.1)
], CYAN)


# GOZLER
add_shape([
    (4.8, 8.0),
    (5.3, 7.8),
    (5.1, 8.2),
    (4.8, 8.0)
], GOLD)

add_shape([
    (6.2, 8.0),
    (5.7, 7.8),
    (5.9, 8.2),
    (6.2, 8.0)
], GOLD)


# AGIZ
add_shape([
    (5.0, 7.4),
    (5.5, 7.2),
    (6.0, 7.4)
], GOLD)


# GOVDE PULLARI
add_shape([
    (5.0, 6.5),
    (5.5, 6.2),
    (6.0, 6.5)
], GOLD, 2)

add_shape([
    (4.8, 5.8),
    (5.5, 5.5),
    (6.2, 5.8)
], GOLD, 2)

add_shape([
    (4.9, 5.1),
    (5.5, 4.8),
    (6.1, 5.1)
], GOLD, 2)


# KUYRUK DETAYLARI
add_shape([(4.8, 4.2), (5.0, 3.7)], GOLD, 2)
add_shape([(3.8, 3.5), (4.3, 3.2)], GOLD, 2)
add_shape([(3.5, 2.4), (4.3, 2.5)], GOLD, 2)
add_shape([(4.3, 1.3), (4.7, 1.9)], GOLD, 2)
add_shape([(5.7, 1.1), (5.7, 1.8)], GOLD, 2)
add_shape([(6.8, 1.4), (6.5, 2.1)], GOLD, 2)


# KOZMIK ENERJI HALKASI
ring = []

for degree in range(0, 361, 15):
    angle = math.radians(degree)

    x = 4.6 * math.cos(angle)
    y = 0.8 * math.sin(angle)

    rotation = math.radians(12)

    rotated_x = (
        x * math.cos(rotation)
        - y * math.sin(rotation)
    )

    rotated_y = (
        x * math.sin(rotation)
        + y * math.cos(rotation)
    )

    ring.append(
        (5.5 + rotated_x, 3.4 + rotated_y)
    )

add_shape(ring, PINK, 2)


# YILDIZLAR
def add_star(x, y, size=0.15):
    add_shape([
        (x - size, y),
        (x + size, y)
    ], GOLD, 2)

    add_shape([
        (x, y - size),
        (x, y + size)
    ], GOLD, 2)


add_star(3.0, 9.8)
add_star(8.8, 9.5)
add_star(1.2, 5.8)
add_star(9.8, 5.8)
add_star(2.0, 1.5)
add_star(9.0, 1.5)