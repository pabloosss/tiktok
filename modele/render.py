"""Rasteryzacja CPU. Pojedyncza klatka jako PIL.Image RGB."""
import ctypes as ct
from functools import lru_cache
import math
from pathlib import Path
import sys

import numpy as np
from PIL import Image

from .model import items


@lru_cache(maxsize=1)
def _load():
    extension = {"win32": ".dll", "darwin": ".dylib"}.get(sys.platform, ".so")
    path = Path(__file__).with_name("renderer" + extension)
    if not path.is_file():
        raise FileNotFoundError("Skompiluj renderer poleceniem python build.py")
    lib = ct.CDLL(str(path))
    lib.drawframe.argtypes = [ct.c_int, ct.c_int, ct.c_void_p, ct.c_void_p, ct.c_int, ct.c_void_p]
    lib.drawframe.restype = None
    return lib


def render(cam=(0, 1.55, 4.35), target=(0, 1.43, 0), w=432, h=None,
           fov=54, roll=0, focus=None, night=0, dof=12):
    """Kąt pionowy fov i obrót roll podaje się w stopniach."""
    if h is None:
        h = w * 16 // 9
    if not (isinstance(w, int) and isinstance(h, int) and w > 0 and h > 0 and w*h <= 16777216):
        raise ValueError("Nieprawidłowa rozdzielczość")
    if len(cam) != 3 or len(target) != 3 or not 1 <= fov <= 179 or not 0 <= night <= 1:
        raise ValueError("Sprawdź położenie, kąt widzenia i oświetlenie")
    if cam[0] == target[0] and cam[2] == target[2]:
        raise ValueError("Kierunek patrzenia nie może być równoległy do osi Y")
    if focus is None:
        focus = math.dist(cam, target)
    focal = h * 0.5 / math.tan(math.radians(fov / 2))
    args = np.array([*cam, *target, focal, math.radians(roll), focus, night, dof], np.float32)
    objects = np.asarray(items, dtype=np.float32).reshape(-1, 21)
    if not np.isfinite(args).all() or not np.isfinite(objects).all():
        raise ValueError("Nieskończone albo nieokreślone współrzędne")
    out = np.empty((h, w, 3), np.uint8)
    _load().drawframe(w, h, args.ctypes.data, objects.ctypes.data, len(objects), out.ctypes.data)
    return Image.fromarray(out)
