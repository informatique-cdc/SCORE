"""Tests for the connector registry."""

import json
import os
import subprocess
import sys

from django.conf import settings

from connectors.models import ConnectorConfig

_LIST_REGISTERED = """
import json

import django

django.setup()

from connectors.base import _REGISTRY

print(json.dumps(sorted(_REGISTRY)))
"""


def test_every_connector_type_is_registered_at_startup():
    # A new process is needed: other tests import connector modules directly,
    # which registers them in this one.
    result = subprocess.run(
        [sys.executable, "-c", _LIST_REGISTERED],
        cwd=settings.BASE_DIR,
        env={**os.environ, "DJANGO_SETTINGS_MODULE": "score.settings"},
        capture_output=True,
        text=True,
        check=True,
    )
    registered = json.loads(result.stdout.splitlines()[-1])
    assert set(registered) == set(ConnectorConfig.ConnectorType.values)
