from __future__ import annotations
import abc
from pathlib import Path
from virtualenv.create.describe import PosixSupports, Python3Supports, WindowsSupports
from virtualenv.create.via_global_ref.builtin.ref import PathRefToDest
from .common import PyPy

class PyPy3(PyPy, Python3Supports, abc.ABC):

    @classmethod
    def exe_stem(cls):
        pass

    @classmethod
    def exe_names(cls, interpreter):
        pass

class PyPy3Posix(PyPy3, PosixSupports):
    """PyPy 3 on POSIX."""

    @classmethod
    def _shared_libs(cls, python_dir):
        pass

    def to_lib(self, src):
        pass

    @classmethod
    def sources(cls, interpreter):
        pass

class Pypy3Windows(PyPy3, WindowsSupports):
    """PyPy 3 on Windows."""

    @property
    def less_v37(self):
        pass

    @classmethod
    def _shared_libs(cls, python_dir):
        pass
__all__ = ['PyPy3', 'PyPy3Posix', 'Pypy3Windows']