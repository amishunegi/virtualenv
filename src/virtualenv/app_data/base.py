"""Application data stored by virtualenv."""
from __future__ import annotations
from abc import ABC, abstractmethod
from contextlib import contextmanager
from virtualenv.info import IS_ZIPAPP

class AppData(ABC):
    """Abstract storage interface for the virtualenv application."""

    @abstractmethod
    def close(self):
        """Called before virtualenv exits."""
        pass

    @abstractmethod
    def reset(self):
        """Called when the user passes in the reset app data."""
        pass

    @abstractmethod
    def py_info(self, path):
        pass

    @abstractmethod
    def py_info_clear(self):
        pass

    @property
    def can_update(self):
        pass

    @abstractmethod
    def embed_update_log(self, distribution, for_py_version):
        pass

    @property
    def house(self):
        pass

    @property
    def transient(self):
        pass

    @abstractmethod
    def wheel_image(self, for_py_version, name):
        pass

    @contextmanager
    def ensure_extracted(self, path, to_folder=None):
        """Some paths might be within the zipapp, unzip these to a path on the disk."""
        pass

    @abstractmethod
    @contextmanager
    def extract(self, path, to_folder):
        pass

    @abstractmethod
    @contextmanager
    def locked(self, path):
        pass

class ContentStore(ABC):

    @abstractmethod
    def exists(self):
        pass

    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self, content):
        pass

    @abstractmethod
    def remove(self):
        pass

    @abstractmethod
    @contextmanager
    def locked(self):
        pass
__all__ = ['AppData', 'ContentStore']