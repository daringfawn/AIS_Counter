"""One instance's database and files, for the scripts here that read them
directly (export_batches.py, export_ground_truth.py).

The server keeps each instance in <app_dir>/instances/<id>/ (app.db, sealed
under the instance's own key, and storage/), with the registry of instances
in <app_dir>/control.db. A script names the instance with --instance (its id
or its name, as `scripts/run.sh manage list-instances` shows them); with only
one active instance it may leave that out. Everything here only reads.
"""
from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.core import config, db, instances  # noqa: E402


@dataclass
class Opened:
    iid: str
    name: str
    store: db.Store
    storage_dir: Path


def add_argument(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--instance", default="",
                        help="the instance to read, by id or name (default: the only active one)")


def open_instance(cfg: config.Config, wanted: str = "") -> Opened:
    """The instance named by id or name, or the only active one. Exits with
    the reason when there is no such instance, or several and none named."""
    control_path = instances.control_path(cfg.app_dir)
    if not control_path.is_file():
        if cfg.database_path.is_file():
            sys.exit(f"{cfg.database_path} is from before instances: start the server once on this version "
                     "(or run `scripts/run.sh manage migrate-instances`) to move it into one")
        sys.exit(f"no database in {cfg.app_dir}")
    control = db.Store(control_path, cfg.secret_key, cfg.encrypt_at_rest)
    rows = [instances.Instance.from_record(record) for _key, record in control.all(db.BUCKET_INSTANCES)]
    active = [row for row in rows if row.status == instances.STATUS_ACTIVE]
    if wanted:
        hits = [row for row in active if row.iid == wanted] or [row for row in active if row.name.lower() == wanted.lower()]
        if not hits:
            sys.exit(f"no active instance {wanted!r} (scripts/run.sh manage list-instances lists them)")
        if len(hits) > 1:
            sys.exit(f"{len(hits)} instances are named {wanted!r}: use the id ({', '.join(row.iid for row in hits)})")
        chosen = hits[0]
    elif len(active) == 1:
        chosen = active[0]
    else:
        names = ", ".join(f"{row.iid} ({row.name})" for row in active) or "none"
        sys.exit(f"this server has {len(active)} active instances: name one with --instance ({names})")
    store = db.Store(instances.database_path(cfg.app_dir, chosen.iid), instances.root(cfg.secret_key, chosen.iid), cfg.encrypt_at_rest)
    return Opened(iid=chosen.iid, name=chosen.name, store=store, storage_dir=instances.storage_dir(cfg.app_dir, chosen.iid))
