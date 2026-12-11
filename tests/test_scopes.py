"""The AIS screens' in-memory state is one set per instance
(app/analysis/scopes.py): images, live activity, auto runs and MATLAB runs
found from one instance are never another's."""
from __future__ import annotations

import pytest

from app.analysis.scopes import Scopes
from app.core import instances
from app.models import ais
from tests.live_config import real_holder


@pytest.fixture
def two(tmp_path):
    cfg = real_holder(tmp_path).get()
    manager = instances.Manager.open(cfg)
    held = []
    for name in ("North", "South"):
        store, release = manager.acquire(manager.create(name).iid)
        held.append((store, release))
    yield cfg, manager, [store for store, _ in held]
    for _, release in held:
        release()
    manager.close()


def test_each_instance_has_its_own_set(two):
    cfg, _manager, (north, south) = two
    scopes = Scopes(local_folders=False)
    a, b = scopes.get(north), scopes.get(south)
    assert a is not b
    assert scopes.get(north) is a
    for part in ("library", "activity", "runs", "matlab"):
        assert getattr(a, part) is not getattr(b, part), part
    assert a.library.root == instances.storage_dir(cfg.app_dir, north.scope) / "ais"
    assert b.library.root == instances.storage_dir(cfg.app_dir, south.scope) / "ais"
    assert a.runs.store is north and b.runs.store is south


def test_an_image_stored_in_one_instance_is_not_in_another(two):
    _cfg, _manager, (north, south) = two
    scopes = Scopes(local_folders=False)
    incoming = scopes.get(north).library.receive()
    incoming.write(b"not an image")
    sha = incoming.sha
    incoming.abort()
    path = scopes.get(north).library._path(sha)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(b"stand-in")
    assert scopes.get(north).library.has(sha)
    assert not scopes.get(south).library.has(sha)


def test_account_ids_that_repeat_do_not_share_matlab_runs_or_activity(two):
    _cfg, _manager, (north, south) = two
    scopes = Scopes(local_folders=False)
    batch = ais.new_batch(north, "b", "upload", 1)
    scopes.get(north).matlab.see(1)
    scopes.get(north).activity.report(batch["id"], 1, {"kind": "auto", "state": "running", "done": 0, "total": 1})
    assert scopes.get(north).matlab.live(1)
    assert not scopes.get(south).matlab.live(1)
    assert scopes.get(north).activity.current()
    assert scopes.get(south).activity.current() == {}
