from __future__ import annotations
import sys
from collections import OrderedDict
if sys.version_info >= (3, 8):
    from importlib.metadata import entry_points
    importlib_metadata_version = ()
else:
    from importlib_metadata import entry_points, version
    importlib_metadata_version = tuple((int(i) for i in version('importlib_metadata').split('.')[:2]))

class PluginLoader:
    _OPTIONS = None
    _ENTRY_POINTS = None

    @classmethod
    def entry_points_for(cls, key):
        pass

    @staticmethod
    def entry_points():
        pass

class ComponentBuilder(PluginLoader):

    def __init__(self, interpreter, parser, name, possible) -> None:
        self.interpreter = interpreter
        self.name = name
        self._impl_class = None
        self.possible = possible
        self.parser = parser.add_argument_group(title=name)
        self.add_selector_arg_parse(name, list(self.possible))

    @classmethod
    def options(cls, key):
        pass

    def add_selector_arg_parse(self, name, choices):
        pass

    def handle_selected_arg_parse(self, options):
        pass

    def populate_selected_argparse(self, selected, app_data):
        pass

    def create(self, options):
        pass
__all__ = ['ComponentBuilder', 'PluginLoader']