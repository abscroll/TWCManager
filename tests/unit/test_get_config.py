import json
from copy import deepcopy
from types import SimpleNamespace
from unittest.mock import Mock

from TWCManager.Control.HTTPControl import CreateHTTPHandlerClass


def test_get_config_redacts_credentials_without_mutating_config():
    config = {
        "account": {"username": "demo", "password": "synthetic-password"},
        "integrations": [
            {"enabled": True, "APIKey": "synthetic-key"},
            {"mqtt_pass": "fake", "db_pass": "fake", "dsn": "fake"},
            {
                "encryption_key": "fake",
                "longLivedToken": "fake",
                "teslaAPIClientSecret": "fake",
                "token": "fake",
            },
        ],
    }
    snapshot = deepcopy(config)
    handler = CreateHTTPHandlerClass(SimpleNamespace(config=config))
    request = Mock()
    request.url.path = "/api/getConfig"

    handler.do_API_GET(request)

    request.send_response.assert_called_once_with(200)
    assert json.loads(request.wfile.write.call_args.args[0]) == {
        "account": {"username": "demo"},
        "integrations": [{"enabled": True}, {}, {}],
    }
    assert config == snapshot
