from rebooterpro_async import (
    DEFAULT_CA_BUNDLE,
    RebooterProClient,
    build_webhook_payload,
)


def test_host_normalization_and_base_url():
    client = RebooterProClient("https://rebooter-pro.local/")
    assert client.host == "rebooter-pro.local"
    assert client.base_url == "https://rebooter-pro.local:443"


def test_ip_target_disables_hostname_verification():
    client = RebooterProClient("192.0.2.10")
    assert client.ssl_context is False


def test_default_ca_bundle_present():
    # The CA is packaged with the library; if it is not found we should return None.
    if DEFAULT_CA_BUNDLE:
        assert DEFAULT_CA_BUNDLE.exists()


def test_build_webhook_payload_defaults_and_override():
    payload = build_webhook_payload("https://ha.example.com/hooks/abc", token="abc123")
    assert payload["port"] == 443
    assert payload["headers"]["Authorization"] == "Bearer abc123"

    override = build_webhook_payload("http://ha.example.com/hooks/abc", port=8123)
    assert override["port"] == 8123
