import sys
import pathlib
import subprocess
import pytest

REPORTS_DIR = pathlib.Path("reports")


def _ejecutar_behave(tag: str, nombre_json: str):
    """Ejecuta Behave filtrado por tag y genera salida pretty + reporte JSON."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    ruta_json = REPORTS_DIR / nombre_json

    comando = [
        sys.executable, "-m", "behave",
        "-t", tag,
        "-f", "pretty",
        "-f", "json",
        "-o", str(ruta_json),
    ]

    resultado = subprocess.run(
        comando,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    print(resultado.stdout)
    if resultado.stderr:
        print(resultado.stderr)

    assert resultado.returncode == 0, f"La suite BDD ({tag}) falló:\n{resultado.stdout}"
    assert ruta_json.exists(), f"No se generó el reporte JSON en {ruta_json}"


@pytest.mark.bdd
@pytest.mark.smoke
def test_behave_smoke():
    """Ejecuta los escenarios BDD etiquetados con @smoke (Login)."""
    _ejecutar_behave("@smoke", "behave_smoke.json")


@pytest.mark.bdd
@pytest.mark.regression
def test_behave_regression():
    """Ejecuta los escenarios BDD etiquetados con @regression (Carrito)."""
    _ejecutar_behave("@regression", "behave_regression.json")