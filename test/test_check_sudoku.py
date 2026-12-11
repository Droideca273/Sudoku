import pytest
from src.check_sudoku import checkSudoku
import casos_test.casos_test_sudoku as casosTest


@pytest.mark.parametrize(
    "sudoku, sano",
    [
        (casosTest.correcto, True),
        (casosTest.numero_repetido_fila_columna, False),
        (casosTest.numero_repetido_columna, False),
        (casosTest.numero_no_presente, False),
        pytest.param(
            casosTest.numero_fuera_del_rango, False, marks=pytest.mark.barricada
        ),
        (casosTest.caracteres, False),
        (casosTest.numeros_reales, False),
        (casosTest.irregular_fila, False),
        (casosTest.irregular_columna, False),
    ],
)
def test_check_sudoku(sudoku, sano):
    assert checkSudoku(sudoku) == sano