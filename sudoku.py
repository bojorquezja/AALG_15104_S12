def imprimir(mat):
    for f in mat:
        print(f)
    print()

def validar(sud, f, c, num):
    if f < 0 or f >= len(lab):        
        return False
    if c < 0 or c >= len(lab[0]):     
        return False
    if sud[f][c] == 0:
        return False
    return True

def sigcelda(sud):
    f = 0
    c = 0
    #
    return f, c

def sudoku(sud , num ):
    f,c = sigcelda(sud)
    if f == -1 and c == -1:
        return True
    else:
        if validar(sud, f, c, num):
            res[f][c] = 1
            imprimir(res)

            if sudoku(sud, res,  ):#Abajo
                return True
            elif sudoku(sud, res,  ): #Derecha
                return True
            elif sudoku(sud, res,  ):#Izquierda
                return True
            elif sudoku(sud, res,  ):#Arriba
                return True
            else:
                res[f][c] = 0
                return False
        else:
            return False


sud = [
    [0, 6, 0, 1, 0, 4, 0, 5, 0],
    [0, 0, 8, 3, 0, 5, 6, 0, 0],
    [2, 0, 0, 0, 0, 0, 0, 0, 1],
    [8, 0, 0, 4, 0, 7, 0, 0, 6],
    [0, 0, 6, 0, 0, 0, 3, 0, 0],
    [7, 0, 0, 9, 0, 1, 0, 0, 4],
    [5, 0, 0, 0, 0, 0, 0, 0, 2],
    [0, 0, 7, 2, 0, 6, 9, 0, 0],
    [0, 4, 0, 5, 0, 8, 0, 7, 0]

]


if sudoku(sud, 0, 0 ):
    print("Resuelto")
else:
    print("IMPOSIBLE")