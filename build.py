"""Lokalna kompilacja renderera. Nie wymaga instalacji systemowej pakietu."""
import os
from pathlib import Path
import shutil
import subprocess
import sys


def main():
    directory = Path(__file__).resolve().parent / "modele"
    extension = {"win32": ".dll", "darwin": ".dylib"}.get(sys.platform, ".so")
    compiler = os.environ.get("CXX") or shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        raise SystemExit("Brakuje g++ lub clang++ obsługującego C++17. Ustaw CXX na ścieżkę do kompilatora.")
    output = directory / ("renderer" + extension)
    flags = ["-dynamiclib"] if sys.platform == "darwin" else ["-shared"]
    if sys.platform == "win32":
        flags += ["-static-libgcc", "-static-libstdc++"]
    else:
        flags += ["-fPIC"]
    subprocess.run([compiler, "-std=c++17", "-O3", *flags, str(directory / "render.cpp"),
                    "-o", str(output)], check=True)
    print("Gotowe", output)


if __name__ == "__main__":
    main()
