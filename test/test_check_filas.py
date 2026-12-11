import pytest
from src.are_rows_valid import are_rows_valid as checkFilas
import casos_test.casos_test_sudoku as casosTest


@pytest.mark.filas_validas
@pytest.mark.parametrize(
    "sudoku, sano",
    [
        (casosTest.correcto, True),
        (casosTest.numero_repetido_fila_columna, False),
        (casosTest.numero_repetido_columna, True),
        (casosTest.numero_no_presente, False),
        pytest.param(
            casosTest.numero_fuera_del_rango, False, marks=pytest.mark.barricada
        ),  # barricada
        # (casosTest.caracteres, True),
        # (casosTest.numeros_reales, True),
        # (casosTest.irregular_fila, True),
        # (casosTest.irregular_columna, True)
    ],
)
def test_check_filas(sudoku, sano):
    assert checkFilas(sudoku) == sano