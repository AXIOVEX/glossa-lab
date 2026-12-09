"""Regression test: a resource-deferred head job must not starve the
jobs queued behind it.

Failure signature (Spec 095 T404 remediation tests, CI and local full
suite, 2026-12-08): a job created with the unregistered 'default'
pipeline stayed pending with empty params for the whole 30 s wait —
its dispatch_wait stamp never landed — whenever a dispatchable job
ahead of it in the queue was being resource-deferred. The engine's
resource gate returned without excluding the deferred job from later
peeks, so peek kept returning the same head job on every iteration
for as long as the machine stayed over the CPU threshold (on a small
CI runner under a full-suite load, that is most of the run), and no
job behind the head was ever evaluated against either gate.

The dispatch gate already excludes undispatchable jobs from peeks for
exactly this reason. The fix gives resource-deferred jobs the same
treatment, bounded by a recheck window: the deferred job is excluded
until its recheck time, then re-evaluated, so it still runs once
resources free up — it just cannot block the queue while it waits.

This test stubs only the resource *sensor* (CPU pinned at 100%) so
the real gates, peek exclusion, and stamping all execute. On the
unfixed code the probe job behind the deferred head is never stamped
and the test times out; on the fixed code the probe earns its
dispatch_wait stamp while the head keeps its resource_wait stamp.
"""

from __future__ import annotations

import time

import pytest

from glossa_lab import engine


@pytest.fixture()
def cpu_saturated(monkeypatch):
    monkeypatch.setattr(
        engine, "_get_system_resources", lambda: (100.0, 999.0, None)
    )


def _wait_for(client, job_id: str, key: str, timeout: float = 20.0):
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        last = client.get(f"/api/v1/jobs/{job_id}").json()
        if key in (last.get("params") or {}):
            return last
        time.sleep(0.5)
    raise AssertionError(f"job {job_id} never gained '{key}'; last={last}")


def test_resource_deferred_head_does_not_starve_queue(client, cpu_saturated):
    head = client.post(
        "/api/v1/jobs",
        json={"name": "starve-head", "pipeline": "char_freq", "params": {}},
    )
    assert head.status_code in (200, 201), head.text
    head_id = head.json()["id"]

    probe = client.post(
        "/api/v1/jobs", json={"name": "starve-probe", "params": {}}
    )
    assert probe.status_code in (200, 201), probe.text
    probe_id = probe.json()["id"]

    try:
        # The head is resource-deferred (it carries the resource_wait
        # stamp and stays pending) ...
        head_job = _wait_for(client, head_id, "resource_wait")
        assert head_job["status"] == "pending"
        # ... and the probe behind it still reaches the dispatch gate
        # and earns its dispatch_wait stamp instead of starving.
        probe_job = _wait_for(client, probe_id, "dispatch_wait")
        assert probe_job["status"] == "pending"
    finally:
        client.delete(f"/api/v1/jobs/{probe_id}")
        client.delete(f"/api/v1/jobs/{head_id}")
