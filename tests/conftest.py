"""Shared fixtures."""

import os
import sys
from pathlib import Path

import pytest
from aiohttp import web

# The tests run the bridge's own control server, from a checkout of its repository.
BRIDGE = Path(os.environ.get("LEAPFROG_BRIDGE_REPO", Path(__file__).parents[2] / "leapfrog-baby-care-bridge"))
sys.path.insert(0, str(BRIDGE / "bridge"))

import leapfrog_control

TOKEN = "test-token"


@pytest.fixture(autouse=True)
def _custom_integrations(enable_custom_integrations):
    """Load the integration from this repository."""


@pytest.fixture
def sent(monkeypatch):
    """Record every message sent to a camera."""
    messages: list[tuple[int, str]] = []
    send = leapfrog_control.Camera._send

    def record(camera, code, payload):
        messages.append((code, payload.hex()))
        send(camera, code, payload)

    monkeypatch.setattr(leapfrog_control.Camera, "_send", record)
    return messages


@pytest.fixture
async def bridge(socket_enabled, monkeypatch):
    """Run the control server with one fake camera."""
    fake = BRIDGE / "tests/fake_camera.py"
    monkeypatch.setattr(leapfrog_control, "NATIVE_COMMAND", (sys.executable, str(fake)))
    monkeypatch.setattr(leapfrog_control, "PTZ_STEP", 0.01)
    server = leapfrog_control.Server(TOKEN)
    server.add_camera("1", {})
    runner = web.AppRunner(server.app())
    await runner.setup()
    site = web.TCPSite(runner, "127.0.0.1", 0)
    await site.start()
    server.port = runner.addresses[0][1]
    yield server
    await runner.cleanup()
