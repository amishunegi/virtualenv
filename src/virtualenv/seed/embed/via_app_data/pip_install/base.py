from __future__ import annotations
import logging
import os
import re
import zipfile
from abc import ABC, abstractmethod
from configparser import ConfigParser
from itertools import chain
from pathlib import Path
from tempfile import mkdtemp
from distlib.scripts import ScriptMaker, enquote_executable
from virtualenv.util.path import safe_delete

class PipInstall(ABC):

    def __init__(self, wheel, creator, image_folder) -> None:
        self._wheel = wheel
        self._creator = creator
        self._image_dir = image_folder
        self._extracted = False
        self.__dist_info = None
        self._console_entry_points = None

    @abstractmethod
    def _sync(self, src, dst):
        pass

    def install(self, version_info):
        pass

    def build_image(self):
        pass

    def _shorten_path_if_needed(self, zip_ref):
        pass

    def _records_text(self, files):
        pass

    def _generate_new_files(self):
        pass

    @property
    def _dist_info(self):
        pass

    @abstractmethod
    def _fix_records(self, extra_record_data):
        pass

    @property
    def _console_scripts(self):
        pass

    def _create_console_entry_point(self, name, value, to_folder, version_info):
        pass

    def _uninstall_previous_version(self):
        pass

    @staticmethod
    def _uninstall_dist(dist):
        pass

    def clear(self):
        pass

    def has_image(self):
        pass

class ScriptMakerCustom(ScriptMaker):

    def __init__(self, target_dir, version_info, executable, name) -> None:
        super().__init__(None, str(target_dir))
        self.clobber = True
        self.set_mode = True
        self.executable = enquote_executable(str(executable))
        self.version_info = (version_info.major, version_info.minor)
        self.variants = {'', 'X', 'X.Y'}
        self._name = name

    def _write_script(self, names, shebang, script_bytes, filenames, ext):
        pass
__all__ = ['PipInstall']