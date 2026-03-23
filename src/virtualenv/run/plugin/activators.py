from __future__ import annotations
from argparse import ArgumentTypeError
from collections import OrderedDict
from .base import ComponentBuilder

class ActivationSelector(ComponentBuilder):

    def __init__(self, interpreter, parser) -> None:
        self.default = None
        possible = OrderedDict(((k, v) for k, v in self.options('virtualenv.activate').items() if v.supports(interpreter)))
        super().__init__(interpreter, parser, 'activators', possible)
        self.parser.description = 'options for activation scripts'
        self.active = None

    def add_selector_arg_parse(self, name, choices):
        pass

    def _extract_activators(self, entered_str):
        pass

    def handle_selected_arg_parse(self, options):
        pass

    def create(self, options):
        pass
__all__ = ['ActivationSelector']