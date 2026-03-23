"""Periodically update bundled versions."""
from __future__ import annotations
import json
import logging
import os
import ssl
import sys
from datetime import datetime, timedelta, timezone
from itertools import groupby
from pathlib import Path
from shutil import copy2
from subprocess import DEVNULL, Popen
from textwrap import dedent
from threading import Thread
from urllib.error import URLError
from urllib.request import urlopen
from virtualenv.app_data import AppDataDiskFolder
from virtualenv.seed.wheels.embed import BUNDLE_SUPPORT
from virtualenv.seed.wheels.util import Wheel
from virtualenv.util.subprocess import CREATE_NO_WINDOW
GRACE_PERIOD_CI = timedelta(hours=1)
GRACE_PERIOD_MINOR = timedelta(days=28)
UPDATE_PERIOD = timedelta(days=14)
UPDATE_ABORTED_DELAY = timedelta(hours=1)

def periodic_update(distribution, of_version, for_py_version, wheel, search_dirs, app_data, do_periodic_update, env):
    pass

def handle_auto_update(distribution, for_py_version, wheel, search_dirs, app_data, env):
    pass

def add_wheel_to_update_log(wheel, for_py_version, app_data):
    pass
DATETIME_FMT = '%Y-%m-%dT%H:%M:%S.%fZ'

def dump_datetime(value):
    pass

def load_datetime(value):
    pass

class NewVersion:

    def __init__(self, filename, found_date, release_date, source) -> None:
        self.filename = filename
        self.found_date = found_date
        self.release_date = release_date
        self.source = source

    @classmethod
    def from_dict(cls, dictionary):
        pass

    def to_dict(self):
        pass

    def use(self, now, ignore_grace_period_minor=False, ignore_grace_period_ci=False):
        pass

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}(filename={self.filename}), found_date={self.found_date}, release_date={self.release_date}, source={self.source})'

    def __eq__(self, other):
        return type(self) == type(other) and all((getattr(self, k) == getattr(other, k) for k in ['filename', 'release_date', 'found_date', 'source']))

    def __ne__(self, other):
        return not self == other

    @property
    def wheel(self):
        pass

class UpdateLog:

    def __init__(self, started, completed, versions, periodic) -> None:
        self.started = started
        self.completed = completed
        self.versions = versions
        self.periodic = periodic

    @classmethod
    def from_dict(cls, dictionary):
        pass

    @classmethod
    def from_app_data(cls, app_data, distribution, for_py_version):
        pass

    def to_dict(self):
        pass

    @property
    def needs_update(self):
        pass

    def _check_start(self, now):
        pass

def trigger_update(distribution, for_py_version, wheel, search_dirs, app_data, env, periodic):
    pass

def do_update(distribution, for_py_version, embed_filename, app_data, search_dirs, periodic):
    pass

def _run_do_update(app_data, distribution, embed_filename, for_py_version, periodic, search_dirs):
    pass

def release_date_for_wheel_path(dest):
    pass

def _request_context():
    pass
_PYPI_CACHE = {}

def _pypi_get_distribution_info_cached(distribution):
    pass

def _pypi_get_distribution_info(distribution):
    pass

def manual_upgrade(app_data, env):
    pass

def _run_manual_upgrade(app_data, distribution, for_py_version, env):
    pass
__all__ = ['NewVersion', 'UpdateLog', 'add_wheel_to_update_log', 'do_update', 'dump_datetime', 'load_datetime', 'manual_upgrade', 'periodic_update', 'release_date_for_wheel_path', 'trigger_update']