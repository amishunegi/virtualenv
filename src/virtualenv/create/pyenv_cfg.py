from __future__ import annotations
import logging
import os
from collections import OrderedDict

class PyEnvCfg:

    def __init__(self, content, path) -> None:
        self.content = content
        self.path = path

    @classmethod
    def from_folder(cls, folder):
        pass

    @classmethod
    def from_file(cls, path):
        pass

    @staticmethod
    def _read_values(path):
        pass

    def write(self):
        pass

    def refresh(self):
        pass

    def __setitem__(self, key, value) -> None:
        self.content[key] = value

    def __getitem__(self, key):
        return self.content[key]

    def __contains__(self, item) -> bool:
        return item in self.content

    def update(self, other):
        pass

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}(path={self.path})'
__all__ = ['PyEnvCfg']