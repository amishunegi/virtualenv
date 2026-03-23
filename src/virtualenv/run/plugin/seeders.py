from __future__ import annotations
from .base import ComponentBuilder

class SeederSelector(ComponentBuilder):

    def __init__(self, interpreter, parser) -> None:
        possible = self.options('virtualenv.seed')
        super().__init__(interpreter, parser, 'seeder', possible)

    def add_selector_arg_parse(self, name, choices):
        pass

    @staticmethod
    def _get_default():
        pass

    def handle_selected_arg_parse(self, options):
        pass

    def create(self, options):
        pass
__all__ = ['SeederSelector']