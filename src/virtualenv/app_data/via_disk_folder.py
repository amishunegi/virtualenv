"""
A rough layout of the current storage goes as:

virtualenv-app-data
├── py - <version> <cache information about python interpreters>
│  └── *.json/lock
├── wheel <cache wheels used for seeding>
│   ├── house
│   │   └── *.whl <wheels downloaded go here>
│   └── <python major.minor> -> 3.9
│       ├── img-<version>
│       │   └── image
│       │           └── <install class> -> CopyPipInstall / SymlinkPipInstall
│       │               └── <wheel name> -> pip-20.1.1-py2.py3-none-any
│       └── embed
│           └── 3 -> json format versioning
│               └── *.json -> for every distribution contains data about newer embed versions and releases
└─── unzip <in zip app we cannot refer to some internal files, so first extract them>
     └── <virtualenv version>
         ├── py_info.py
         ├── debug.py
         └── _virtualenv.py
"""
from __future__ import annotations
import json
import logging
from abc import ABC
from contextlib import contextmanager, suppress
from hashlib import sha256
from virtualenv.util.lock import ReentrantFileLock
from virtualenv.util.path import safe_delete
from virtualenv.util.zipapp import extract
from virtualenv.version import __version__
from .base import AppData, ContentStore

class AppDataDiskFolder(AppData):
    """Store the application data on the disk within a folder layout."""
    transient = False
    can_update = True

    def __init__(self, folder) -> None:
        self.lock = ReentrantFileLock(folder)

    def __repr__(self) -> str:
        return f'{type(self).__name__}({self.lock.path})'

    def __str__(self) -> str:
        return str(self.lock.path)

    def reset(self):
        pass

    def close(self):
        """Do nothing."""
        pass

    @contextmanager
    def locked(self, path):
        pass

    @contextmanager
    def extract(self, path, to_folder):
        pass

    @property
    def py_info_at(self):
        pass

    def py_info(self, path):
        pass

    def py_info_clear(self):
        """clear py info."""
        pass

    def embed_update_log(self, distribution, for_py_version):
        pass

    @property
    def house(self):
        pass

    def wheel_image(self, for_py_version, name):
        pass

class JSONStoreDisk(ContentStore, ABC):

    def __init__(self, in_folder, key, msg, msg_args) -> None:
        self.in_folder = in_folder
        self.key = key
        self.msg = msg
        self.msg_args = (*msg_args, self.file)

    @property
    def file(self):
        pass

    def exists(self):
        pass

    def read(self):
        pass

    def remove(self):
        pass

    @contextmanager
    def locked(self):
        pass

    def write(self, content):
        pass

class PyInfoStoreDisk(JSONStoreDisk):

    def __init__(self, in_folder, path) -> None:
        key = sha256(str(path).encode('utf-8')).hexdigest()
        super().__init__(in_folder, key, 'python info of %s', (path,))

class EmbedDistributionUpdateStoreDisk(JSONStoreDisk):

    def __init__(self, in_folder, distribution) -> None:
        super().__init__(in_folder, distribution, 'embed update of distribution %s', (distribution,))
__all__ = ['AppDataDiskFolder', 'JSONStoreDisk', 'PyInfoStoreDisk']