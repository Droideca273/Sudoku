import pytest
from src.are_elements_integers import are_elements_integers as checkNumerosValidos
import casos_test.casos_test_sudoku as casosTest


@pytest.mark.numeros_validos
@pytest.mark.parametrize(
    "sudoku, sano",
    [
        (casosTest.correcto, True),
        (casosTest.numero_repetido_fila_columna, True),
        (casosTest.numero_repetido_columna, True),
        (casosTest.numero_no_presente, True),
        (casosTest.numero_fuera_del_rango, False),
        (casosTest.caracteres, False),
        (casosTest.numeros_reales, False),
        (casosTest.irregular_fila, False),
        (casosTest.irregular_columna, True),
    ],
)
def test_check_numeros_validos(sudoku, sano):
    assert checkNumerosValidos(sudoku) == sano