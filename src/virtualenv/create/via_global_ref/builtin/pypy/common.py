from __future__ import annotations
import abc
from pathlib import Path
from virtualenv.create.via_global_ref.builtin.ref import PathRefToDest, RefMust, RefWhen
from virtualenv.create.via_global_ref.builtin.via_global_self_do import ViaGlobalRefVirtualenvBuiltin

class PyPy(ViaGlobalRefVirtualenvBuiltin, abc.ABC):

    @classmethod
    def can_describe(cls, interpreter):
        pass

    @classmethod
    def _executables(cls, interpreter):
        pass

    @classmethod
    def executables(cls, interpreter):
        pass

    @classmethod
    def exe_names(cls, interpreter):
        pass

    @classmethod
    def sources(cls, interpreter):
        pass

    @classmethod
    def _add_shared_libs(cls, interpreter):
        pass

    @classmethod
    def _shared_libs(cls, python_dir):
        pass
__all__ = ['PyPy']