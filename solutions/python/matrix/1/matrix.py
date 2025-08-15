class Matrix:
    def __init__(self, matrix_string):
        self.matrix_string = matrix_string

    def row(self, index):
        tab = self.matrix_string.split("\n")
        return list(map(int, tab[index-1].split(" ")))

    def column(self, index):
        tab_col = self.matrix_string.split("\n")
        tableau = []
        for i in range(len(tab_col)):
            tableau.append(list(map(int, tab_col[i].split(" "))))
        result = []
        for j in range(len(tableau)):
            result.append(tableau[j][index-1])
        return result
