import json

from python_alltools.cli.main import main


def test_cli_inspect_outputs_json(tmp_path, capsys):
    source = tmp_path / "sample.py"
    source.write_text("def hello():\n    return 'world'\n", encoding="utf-8")
    assert main(["inspect", str(source)]) == 0
    output = json.loads(capsys.readouterr().out)
    assert output["syntax_valid"] is True
    assert output["functions"] == ["hello"]


def test_cli_hash_outputs_digest(tmp_path, capsys):
    source = tmp_path / "value.txt"
    source.write_text("hello", encoding="utf-8")
    assert main(["hash", str(source)]) == 0
    assert len(capsys.readouterr().out.strip()) == 64
