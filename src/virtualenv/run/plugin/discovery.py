from __future__ import annotations
from .base import PluginLoader

class Discovery(PluginLoader):
    """Discovery plugins."""

def get_discover(parser, args):
    pass

def _get_default_discovery(discover_types):
    pass
__all__ = ['Discovery', 'get_discover']