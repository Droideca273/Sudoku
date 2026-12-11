def are_columns_valid(sudoku):

    assert isinstance(sudoku, list)

    for columna in range(len(sudoku)):

        numerosEnColumna = []
        for elemento in range(len(sudoku)):

            numerosEnColumna.append(sudoku[elemento][columna])
        for numero in range(1, len(sudoku) + 1):

            if numero not in numerosEnColumna:
                return False
            
    return True