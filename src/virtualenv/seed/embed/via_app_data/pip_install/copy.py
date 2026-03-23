from __future__ import annotations
import os
from pathlib import Path
from virtualenv.util.path import copy
from .base import PipInstall

class CopyPipInstall(PipInstall):

    def _sync(self, src, dst):
        pass

    def _generate_new_files(self):
        pass

    def _cache_files(self):
        pass

    def _fix_records(self, new_files):
        pass
__all__ = ['CopyPipInstall']