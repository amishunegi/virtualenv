from __future__ import annotations
from operator import attrgetter
from zipfile import ZipFile

class Wheel:

    def __init__(self, path) -> None:
        self.path = path
        self._parts = path.stem.split('-')

    @classmethod
    def from_path(cls, path):
        pass

    @property
    def distribution(self):
        pass

    @property
    def version(self):
        pass

    @property
    def version_tuple(self):
        pass

    @staticmethod
    def as_version_tuple(version):
        pass

    @property
    def name(self):
        pass

    def support_py(self, py_version):
        pass

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}({self.path})'

    def __str__(self) -> str:
        return str(self.path)

def discover_wheels(from_folder, distribution, version, for_py_version):
    pass

class Version:
    bundle = 'bundle'
    embed = 'embed'
    non_version = (bundle, embed)

    @staticmethod
    def of_version(value):
        pass

    @staticmethod
    def as_pip_req(distribution, version):
        pass

    @staticmethod
    def as_version_spec(version):
        pass
__all__ = ['Version', 'Wheel', 'discover_wheels']