from __future__ import annotations
import re
from abc import ABC
from collections import OrderedDict
from pathlib import Path
from virtualenv.create.describe import PosixSupports, WindowsSupports
from virtualenv.create.via_global_ref.builtin.ref import RefMust, RefWhen
from virtualenv.create.via_global_ref.builtin.via_global_self_do import ViaGlobalRefVirtualenvBuiltin

class CPython(ViaGlobalRefVirtualenvBuiltin, ABC):

    @classmethod
    def can_describe(cls, interpreter):
        pass

    @classmethod
    def exe_stem(cls):
        pass

class CPythonPosix(CPython, PosixSupports, ABC):
    """Create a CPython virtual environment on POSIX platforms."""

    @classmethod
    def _executables(cls, interpreter):
        pass

class CPythonWindows(CPython, WindowsSupports, ABC):

    @classmethod
    def _executables(cls, interpreter):
        pass

    @classmethod
    def host_python(cls, interpreter):
        pass

def is_mac_os_framework(interpreter):
    pass

def is_macos_brew(interpreter):
    pass
_BREW = re.compile('/(usr/local|opt/homebrew)/(opt/python@3\\.\\d{1,2}|Cellar/python@3\\.\\d{1,2}/3\\.\\d{1,2}\\.\\d{1,2})/Frameworks/Python\\.framework/Versions/3\\.\\d{1,2}')
__all__ = ['CPython', 'CPythonPosix', 'CPythonWindows', 'is_mac_os_framework', 'is_macos_brew']