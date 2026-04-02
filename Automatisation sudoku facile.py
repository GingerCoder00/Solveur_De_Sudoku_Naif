# Créé par leguludec, le 18/10/2025 en Python 3.7
from copy import deepcopy
import time

possible = [[j for j in range(1,10)] for i in range(81)]
facile = [
[0,3,8,0,9,0,0,0,0],
[9,0,0,4,0,8,6,0,2],
[0,7,0,2,0,0,1,0,0],
[0,0,0,0,0,1,2,0,6],
[0,0,4,0,0,0,8,0,0],
[7,0,3,8,0,0,0,0,0],
[0,0,7,0,0,2,0,6,0],
[1,0,9,3,0,5,0,0,7],
[0,0,0,0,1,0,3,8,0]
]
sudoku = deepcopy(facile)

def update():
    """Cette fonction met à jour le sudoku en modifiant la liste
    possible"""
    for ligne in range(9):
        for colonne in range(9):
            if sudoku[ligne][colonne] != 0:
                possible[ligne*9+colonne] = [sudoku[ligne][colonne]]
    for i in range(81):
        if len(possible[i]) == 1:
            sudoku[i//9][i%9] = possible[i][0]
        
def affichage(sudoku):
    """Cette fcontion affiche dans le terminal la grille de sudoku"""
    print(f"""-------------------------
| {sudoku[0][0]} {sudoku[0][1]} {sudoku[0][2]} | {sudoku[0][3]} {sudoku[0][4]} {sudoku[0][5]} | {sudoku[0][6]} {sudoku[0][7]} {sudoku[0][8]} |
| {sudoku[1][0]} {sudoku[1][1]} {sudoku[1][2]} | {sudoku[1][3]} {sudoku[1][4]} {sudoku[1][5]} | {sudoku[1][6]} {sudoku[1][7]} {sudoku[1][8]} |
| {sudoku[2][0]} {sudoku[2][1]} {sudoku[2][2]} | {sudoku[2][3]} {sudoku[2][4]} {sudoku[2][5]} | {sudoku[2][6]} {sudoku[2][7]} {sudoku[2][8]} |
-------------------------
| {sudoku[3][0]} {sudoku[3][1]} {sudoku[3][2]} | {sudoku[3][3]} {sudoku[3][4]} {sudoku[3][5]} | {sudoku[3][6]} {sudoku[3][7]} {sudoku[3][8]} |
| {sudoku[4][0]} {sudoku[4][1]} {sudoku[4][2]} | {sudoku[4][3]} {sudoku[4][4]} {sudoku[4][5]} | {sudoku[4][6]} {sudoku[4][7]} {sudoku[4][8]} |
| {sudoku[5][0]} {sudoku[5][1]} {sudoku[5][2]} | {sudoku[5][3]} {sudoku[5][4]} {sudoku[5][5]} | {sudoku[5][6]} {sudoku[5][7]} {sudoku[5][8]} |
-------------------------
| {sudoku[6][0]} {sudoku[6][1]} {sudoku[6][2]} | {sudoku[6][3]} {sudoku[6][4]} {sudoku[6][5]} | {sudoku[6][6]} {sudoku[6][7]} {sudoku[6][8]} |
| {sudoku[7][0]} {sudoku[7][1]} {sudoku[7][2]} | {sudoku[7][3]} {sudoku[7][4]} {sudoku[7][5]} | {sudoku[7][6]} {sudoku[7][7]} {sudoku[7][8]} |
| {sudoku[8][0]} {sudoku[8][1]} {sudoku[8][2]} | {sudoku[8][3]} {sudoku[8][4]} {sudoku[8][5]} | {sudoku[8][6]} {sudoku[8][7]} {sudoku[8][8]} |
-------------------------""")
    
                
def nbr_zero(sudoku):
    """Cette fonction prend en parametre le sudoku est renvoit 
    le nombre de zero donc de cases qu'il faut trouver"""
    nbr = 0
    for ligne in range(9):
        for colonne in range(9):
            if possible[ligne*9+colonne] == 0:
                nbr += 1
    return nbr
def filtre_en_ligne(ligne):
    """Cette fonction filtre le sudoku pour ne pas avoir de meme
    chiffre sur la meme ligne"""
    tab_supp = []
    for nombre in sudoku[ligne]:
        if nombre != 0:
            tab_supp.append(nombre)
    for colonne in range(9):
        if sudoku[ligne][colonne] == 0:
            possible[ligne*9+colonne] = [elt for elt in possible[ligne*9+colonne] if elt not in tab_supp]

def filtre_en_colonne(colonne):
    """Cette fonction filtre le sudoku pour ne pas avoir de meme
    chiffre sur la meme colonne"""
    tab_supp = []
    ligne = 0
    for lignes in range(9):
        if sudoku[ligne][colonne] != 0:
            tab_supp.append(sudoku[ligne][colonne])
        ligne += 1
    for ligne2 in range(9):
        if sudoku[ligne2][colonne] == 0:
            possible[ligne2*9+colonne] = [elt for elt in possible[ligne2*9+colonne] if elt not in tab_supp]

def filtre_en_bloc(bloc):
    """Cette fontion filtre le sudoku pour ne pas avoir de meme chiffre dans le même bloc"""
    tab_supp = []
    bloc_lignes = (bloc//3)*3
    bloc_colonnes = (bloc%3)*3
    for blocs in range(bloc_lignes, bloc_lignes + 3):
        for blocss in range(bloc_colonnes, bloc_colonnes + 3):
            if sudoku[blocs][blocss] != 0:
                tab_supp.append(sudoku[blocs][blocss])
    for blocs in range(bloc_lignes, bloc_lignes + 3):
        for blocss in range(bloc_colonnes, bloc_colonnes + 3):
            if sudoku[blocs][blocss] == 0:
                possible[blocs*9 + blocss] = [elt for elt in possible[blocs*9 + blocss] if elt not in tab_supp]


for x in range(1000):
    for i in range(9):
        filtre_en_ligne(i)
        filtre_en_colonne(i)
        filtre_en_bloc(i)
    update()
affichage(sudoku)