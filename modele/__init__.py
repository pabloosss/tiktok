"""Proceduralne postacie 3D i rekwizyty. Czas t podaje się w sekundach."""
from math import sin, cos
from .model import clear, point, group, box, ball, cyl, cone, rod
from .actors_r6 import person
from .creatures import baby, slime, direwolf, guard, goldguard
from .monster import monster
from .noc import dog, nightkeeper
from .sufit import ceiling
from .render import render
from . import props

PEOPLE = ("boy", "kuba", "teacher", "pj", "mom", "dad", "grandma", "dentist")
CHARACTERS = PEOPLE + ("baby", "wolf", "guard", "guardian", "monster", "slime", "nightkeeper", "dog", "ceiling")
PROPS = ("shield", "sword", "wood", "bracelet", "key", "coins", "radio", "watch",
         "parcel", "bag", "cash", "slipper", "drill", "webcam",
         "cake", "toyball", "wardrobe", "heart", "bed")


def actor(name, t, *, left=None, right=None, **pose):
    """Dodaje postać do bieżącej geometrii. Zwraca pozycje dłoni w świecie lub znaczniki modelu."""
    if name in PEOPLE:
        pose.setdefault("blink", max(0, 1 - abs((t + 1.24) % 3.23 - 1.6) * 11))
        hands = person(name, t, **pose)
        for hand, item in zip(hands, (left, right)):
            if item is None:
                continue
            if callable(item):
                item = (item, (0, 0, 0), 1)
            shape, angles, scale = item
            with group(hand, angles, scale):
                shape()
        return tuple(point(h) for h in hands)
    if left is not None or right is not None:
        raise ValueError("Uchwyty left i right są dostępne dla modeli z PEOPLE")
    if name == "wolf":
        pose.setdefault("leap", 0)
        pose.setdefault("snarl", .4)
    functions = dict(wolf=direwolf, guard=guard, guardian=goldguard, baby=baby,
                     monster=monster, slime=slime, nightkeeper=nightkeeper, dog=dog,
                     ceiling=ceiling)
    if name not in functions:
        raise ValueError(f"Nieznana postać {name}. Wybierz {', '.join(CHARACTERS)}")
    return functions[name](t, **pose)


def demo(name, t):
    """Krótki przykład animacji modelu. Ruch nie jest uzależniony od liczby klatek."""
    if name in PEOPLE:
        kw = dict(arms=(12, 14), head=(2*sin(t*3), 9*sin(t*2), 3*cos(t*3)),
                  stride=.44*sin(t*6))
        if name == "boy":
            kw.update(arms=(16, 123+18*sin(t*6)), wave=(3, 17), talk=.34+.32*cos(t*16))
        elif name == "kuba":
            kw.update(arms=(19, 17), wave=(43, 12), left=(props.shield, (7, -16, 0), .79))
        elif name == "teacher":
            kw.update(arms=(36, 16), wave=(46, 9), left=props.radio, mood="neutral")
        return actor(name, t, **kw)
    if name == "wolf":
        return actor(name, t, snarl=.52+.39*sin(4*t))
    if name == "guard":
        return actor(name, t, w=6*t, sw=1)
    if name == "monster":
        return actor(name, t, step=.41*sin(4*t), lift=.4*cos(4*t), roar=.43+.42*sin(3*t))
    if name == "nightkeeper":
        return actor(name, t, phase=t * .82)
    if name == "dog":
        return actor(name, t, walk=.72*sin(t*9))
    if name == "ceiling":
        return actor(name, t, emerge=1, jaw=.62+.34*sin(6*t))
    if name == "cake":
        return props.cake(t)
    if name == "wardrobe":
        return props.wardrobe(t, opening=.5+.5*sin(2*t), eyes=1)
    if name == "toyball":
        return props.toyball(angle=160*t)
    if name == "heart":
        return props.heart(t)
    if name in PROPS:
        shape = getattr(props, name)
        return shape(t % 1) if name == "watch" else shape()
    return actor(name, t)
