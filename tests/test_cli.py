from pypi_template.cli import main


def test_cli_prints_greeting(capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["Codex"]) == 0
    assert capsys.readouterr().out == "Hello, Codex!\n"
