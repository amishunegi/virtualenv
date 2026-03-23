"""Implement https://www.python.org/dev/peps/pep-0514/ to discover interpreters - Windows only."""
from __future__ import annotations
import os
import re
import winreg
from logging import basicConfig, getLogger
LOGGER = getLogger(__name__)

def enum_keys(key):
    pass

def get_value(key, value_name):
    pass

def discover_pythons():
    pass

def process_set(hive, hive_name, key, flags, default_arch):
    pass

def process_company(hive_name, company, root_key, default_arch):
    pass

def process_tag(hive_name, company, company_key, tag, default_arch):
    pass

def load_exe(hive_name, company, company_key, tag):
    pass

def load_arch_data(hive_name, company, tag, tag_key, default_arch):
    pass

def parse_arch(arch_str):
    pass

def load_version_data(hive_name, company, tag, tag_key):
    pass

def parse_version(version_str):
    pass

def msg(path, what):
    pass

def _run():
    pass
if __name__ == '__main__':
    _run()