from __future__ import annotations
from abc import ABC
from collections import OrderedDict
from pathlib import Path
from virtualenv.info import IS_WIN

class Describe:
    """Given a host interpreter tell us information about what the created interpreter might look like."""
    suffix = '.exe' if IS_WIN else ''

    def __init__(self, dest, interpreter) -> None:
        self.interpreter = interpreter
        self.dest = dest
        self._stdlib = None
        self._stdlib_platform = None
        self._system_stdlib = None
        self._conf_vars = None

    @property
    def bin_dir(self):
        pass

    @property
    def script_dir(self):
        pass

    @property
    def purelib(self):
        pass

    @property
    def platlib(self):
        pass

    @property
    def libs(self):
        pass

    @property
    def stdlib(self):
        pass

    @property
    def stdlib_platform(self):
        pass

    @property
    def _config_vars(self):
        pass

    def _calc_config_vars(self, to):
        pass

    @classmethod
    def can_describe(cls, interpreter):
        """Knows means it knows how the output will look."""
        pass

    @property
    def env_name(self):
        pass

    @property
    def exe(self):
        pass

    @classmethod
    def exe_stem(cls):
        """Executable name without suffix - there seems to be no standard way to get this without creating it."""
        pass

    def script(self, name):
        pass

class Python3Supports(Describe, ABC):

    @classmethod
    def can_describe(cls, interpreter):
        pass

class PosixSupports(Describe, ABC):

    @classmethod
    def can_describe(cls, interpreter):
        pass

class WindowsSupports(Describe, ABC):

    @classmethod
    def can_describe(cls, interpreter):
        pass
__all__ = ['Describe', 'PosixSupports', 'Python3Supports', 'WindowsSupports']