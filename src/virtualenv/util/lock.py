"""holds locking functionality that works across processes."""
from __future__ import annotations
import logging
import os
from abc import ABC, abstractmethod
from contextlib import contextmanager, suppress
from pathlib import Path
from threading import Lock, RLock
from filelock import FileLock, Timeout

class _CountedFileLock(FileLock):

    def __init__(self, lock_file) -> None:
        parent = os.path.dirname(lock_file)
        if not os.path.isdir(parent):
            with suppress(OSError):
                os.makedirs(parent)
        super().__init__(lock_file)
        self.count = 0
        self.thread_safe = RLock()

    def acquire(self, timeout=None, poll_interval=0.05):
        pass

    def release(self, force=False):
        pass
_lock_store = {}
_store_lock = Lock()

class PathLockBase(ABC):

    def __init__(self, folder) -> None:
        path = Path(folder)
        self.path = path.resolve() if path.exists() else path

    def __repr__(self) -> str:
        return f'{self.__class__.__name__}({self.path})'

    def __truediv__(self, other):
        return type(self)(self.path / other)

    @abstractmethod
    def __enter__(self):
        raise NotImplementedError

    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        raise NotImplementedError

    @abstractmethod
    @contextmanager
    def lock_for_key(self, name, no_block=False):
        pass

    @abstractmethod
    @contextmanager
    def non_reentrant_lock_for_key(self, name):
        pass

class ReentrantFileLock(PathLockBase):

    def __init__(self, folder) -> None:
        super().__init__(folder)
        self._lock = None

    def _create_lock(self, name=''):
        pass

    @staticmethod
    def _del_lock(lock):
        pass

    def __del__(self) -> None:
        self._del_lock(self._lock)

    def __enter__(self):
        self._lock = self._create_lock()
        self._lock_file(self._lock)

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._release(self._lock)
        self._del_lock(self._lock)
        self._lock = None

    def _lock_file(self, lock, no_block=False):
        pass

    @staticmethod
    def _release(lock):
        pass

    @contextmanager
    def lock_for_key(self, name, no_block=False):
        pass

    @contextmanager
    def non_reentrant_lock_for_key(self, name):
        pass

class NoOpFileLock(PathLockBase):

    def __enter__(self):
        raise NotImplementedError

    def __exit__(self, exc_type, exc_val, exc_tb):
        raise NotImplementedError

    @contextmanager
    def lock_for_key(self, name, no_block=False):
        pass

    @contextmanager
    def non_reentrant_lock_for_key(self, name):
        pass
__all__ = ['NoOpFileLock', 'ReentrantFileLock', 'Timeout']