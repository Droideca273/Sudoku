import pytest
from src.is_square_matrix import is_square_matrix as checkCuadrado
import casos_test.casos_test_sudoku as casosTest


@pytest.mark.es_cuadrado
@pytest.mark.parametrize(
    "sudoku, sano",
    [
        (casosTest.correcto, True),
        (casosTest.numero_repetido_fila_columna, True),
        (casosTest.numero_repetido_columna, True),
        (casosTest.numero_no_presente, True),
        (casosTest.numero_fuera_del_rango, True),
        (casosTest.caracteres, True),
        (casosTest.numeros_reales, True),
        (casosTest.irregular_fila, False),
        (casosTest.irregular_columna, False),
    ],
)
def test_check_cuadrado(sudoku, sano):
    assert checkCuadrado(sudoku) == sano