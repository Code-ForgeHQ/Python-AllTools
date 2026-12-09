from python_alltools.sdk import Client


def test_client_exposes_builtin_tools():
    with Client() as client:
        assert "math.describe" in client.list_tools()
        result = client.run("math.describe", values=[2, 4, 6])
        assert result.ok
        assert result.output["mean"] == 4
