from importlib.metadata import version, PackageNotFoundError
from . import search


try:
    __version__ = version("kimi-search")
except PackageNotFoundError:
    __version__ = "0.1.0"



__all__ = ["search"]