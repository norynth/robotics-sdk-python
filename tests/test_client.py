from norynth_robotics import Client


def test_client_initialization():
    client = Client(api_key="test_key")
    assert client.api_key == "test_key"
    assert client.base_url == "https://api.robotics.norynth.com/v1"
    client.close()
