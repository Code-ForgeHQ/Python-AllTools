from python_alltools.development.inspector import inspect_source


def test_inspector_reports_symbols_and_imports():
    report = inspect_source(
        "import json\nclass Worker:\n    def run(self):\n        return json.dumps({})\n"
    )
    assert report.syntax_valid
    assert report.classes == ("Worker",)
    assert report.functions == ("run",)
    assert report.imports == ("json",)


def test_inspector_reports_syntax_error_without_execution():
    report = inspect_source("def broken(:\n    pass")
    assert not report.syntax_valid
    assert "line 1" in report.syntax_error
