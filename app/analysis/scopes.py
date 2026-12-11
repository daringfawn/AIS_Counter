"""The AIS screens' in-memory state, one set per instance.

Each instance is a closed world (spec INST-1): its own database and its own
files. What the AIS screens keep in memory follows it, so nothing one
instance stored, ran or reported is ever found from another:

    library   stored images under the instance's storage/ais/ and their caches
    activity  the live progress people report on each batch
    runs      auto runs the server does itself (auto_runner.py), with their worker
    matlab    runs on their way to someone's MATLAB helper (account ids repeat
              across instances, so these are keyed by instance too)

A set is made the first time a request of that instance needs it, from the
store the request is bound to (routes.helpers.get_store), and keyed by that
store's scope. The store it holds is replaced by the latest request's, so a
background run and a fetch from an Open-path folder always use the
instance's current database handle, never one from control or another
instance.
"""
from __future__ import annotations

import threading
from dataclasses import dataclass

from app.analysis.auto_runner import AutoRuns
from app.analysis.matlab_jobs import Jobs
from app.analysis.service import Library
from app.core.db import Store
from app.models import ais as batches


@dataclass
class Scope:
    store: Store
    library: Library
    activity: batches.Activity
    runs: AutoRuns
    matlab: Jobs


class Scopes:
    def __init__(self, local_folders: bool) -> None:
        # Files an Open-path batch recorded can be fetched for anyone viewing
        # it, but only while local folders are allowed at all.
        self._local_folders = local_folders
        self._lock = threading.Lock()
        self._scopes: dict[str, Scope] = {}

    @staticmethod
    def key(store: Store) -> str:
        """The instance id; a database opened without one (tools, some
        tests) is keyed by its file instead."""
        return store.scope or str(store.path)

    def get(self, store: Store) -> Scope:
        key = self.key(store)
        with self._lock:
            scope = self._scopes.get(key)
            if scope is None:
                scope = self._make(store)
                self._scopes[key] = scope
            elif scope.store is not store:
                scope.store = store
                scope.runs.store = store
            return scope

    def peek(self, store: Store) -> Scope | None:
        """The set of an instance if one was made, without making it."""
        with self._lock:
            return self._scopes.get(self.key(store))

    def _make(self, store: Store) -> Scope:
        holder: list[Scope] = []

        def current() -> Store:
            return holder[0].store

        resolver = (lambda sha: batches.local_path_for(current(), sha)) if self._local_folders else None
        library = Library(store.storage_dir, resolver, lambda sha: batches.manifest_for(current(), sha))
        activity = batches.Activity()
        scope = Scope(store=store, library=library, activity=activity,
                      runs=AutoRuns(library, store, activity), matlab=Jobs())
        holder.append(scope)
        return scope
