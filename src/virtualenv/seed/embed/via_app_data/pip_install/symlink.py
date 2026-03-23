from __future__ import annotations
import os
from stat import S_IREAD, S_IRGRP, S_IROTH
from subprocess import PIPE, Popen
from virtualenv.util.path import safe_delete, set_tree
from .base import PipInstall

class SymlinkPipInstall(PipInstall):

    def _sync(self, src, dst):
        pass

    def _generate_new_files(self):
        pass

    def _fix_records(self, new_files):
        pass

    def build_image(self):
        pass

    def clear(self):
        pass
__all__ = ['SymlinkPipInstall']