"""Testes do renomeador em pastas temporárias. Não lê o conteúdo para decidir o nome."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / "file_renamer.py"


def run(pasta: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(pasta), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_colisao_no_lote() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        pasta = Path(tmp)
        (pasta / "Área.txt").write_text("um", encoding="utf-8")
        (pasta / "Area.txt").write_text("dois", encoding="utf-8")
        r = run(pasta)
        assert r.returncode == 0, r.stderr
        assert "colisão" in r.stdout.lower()
        assert (pasta / "Área.txt").read_text(encoding="utf-8") == "um"
        assert (pasta / "Area.txt").read_text(encoding="utf-8") == "dois"
        assert not (pasta / "area.txt").exists()


def test_simular_nao_renomeia() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        pasta = Path(tmp)
        (pasta / "Relatório Final.txt").write_text("x", encoding="utf-8")
        r = run(pasta, "--simular")
        assert r.returncode == 0, r.stderr
        assert "Simulação" in r.stdout
        assert (pasta / "Relatório Final.txt").exists()
        assert list(pasta.iterdir()) == [pasta / "Relatório Final.txt"]


def test_renomear_um_ficheiro() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        pasta = Path(tmp)
        (pasta / "Relatório Final.txt").write_text("x", encoding="utf-8")
        r = run(pasta)
        assert r.returncode == 0, r.stderr
        assert (pasta / "relatorio_final.txt").read_text(encoding="utf-8") == "x"
        assert not (pasta / "Relatório Final.txt").exists()


if __name__ == "__main__":
    test_colisao_no_lote()
    test_simular_nao_renomeia()
    test_renomear_um_ficheiro()
    print("ok")
