from __future__ import annotations
import os
import sys
from abc import ABC, abstractmethod
from .activator import Activator
if sys.version_info >= (3, 10):
    from importlib.resources import files

    def read_binary(module_name: str, filename: str) -> bytes:
        pass
else:
    from importlib.resources import read_binary

class ViaTemplateActivator(Activator, ABC):

    @abstractmethod
    def templates(self):
        pass

    def generate(self, creator):
        pass

    def replacements(self, creator, dest_folder):
        pass

    def _generate(self, replacements, templates, to_folder, creator):
        pass

    def as_name(self, template):
        pass

    def instantiate_template(self, replacements, template, creator):
        pass

    @staticmethod
    def _repr_unicode(creator, value):
        pass
__all__ = ['ViaTemplateActivator']