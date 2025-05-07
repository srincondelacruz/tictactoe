"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_contador = sum(row.count(X) for row in board)
    o_contador = sum(row.count(O) for row in board)

    if x_contador > o_contador:
        return O
    else:
        return X



def actions(board):
    acciones = set()

    for i in range(3): # Vamos fila por fila
        for j in range(3): # Dentro de cada fila, recorremos celda por celda
            if board[i][j] == EMPTY: # Si la celda es EMPTY añadimos un set
                acciones.add((i,j))

    return acciones

def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action # Extraer i y j
    if board[i][j] != EMPTY: # Verificar si la celda está vacía
        raise Exception("Invalid action")
    
    nuevo_tablero = copy.deepcopy(board) # Crear una copia profunda del tablero
    jugador = player(board) # Obtener quién juega
    nuevo_tablero[i][j] = jugador # Hacer el movimiento en la copia

    return nuevo_tablero # Retornar la copia modificada



def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Revisar filas
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != EMPTY:
            return board[i][0]
        
    # Revisar columnas
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] != EMPTY:
            return board[0][j]

    # Revisar diagonal arriba izq abajo der
    if board[0][0] == board[1][1] == board[2][2] != EMPTY:
        return board[0][0]
    
    # Revisar diagonal arriba der abajo izq
    if board[0][2] == board[1][1] == board[2][0] != EMPTY:
        return board[0][2]

    #Si nadie ha ganado empate
    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None: # Si hay 3 posiciones con X u O hay ganador 
        return True  
    
    for row in board: # Si hay algun espacio en las filas de la tabla devuelve falso
        if EMPTY in row:
            return False

    return True # Si no es empate


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """

    ganador = winner(board) # Guardamos en variable el estado(ganador)

    if ganador == X: # Si hay 3 posiciones de X en la direccion que sea (winner(board)) devuelve 1 X ha ganado
        return 1
    elif ganador == O: # Si hay 3 posiciones de O en la direccion que sea (winner(board)) devuelve 1 O ha ganado
        return -1
    else: 
        return 0  # Si no hay posiciones posiciones vacias y no hay ganador (winner(board)) devuelve 0 



def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """

    if terminal(board): # Si el terminal es True devolvemos None ya que el juego ha quedado en empate o tiene un ganador
        return None
    
    jugador_actual = player(board) # Obtenemos el jugador actual 

    if jugador_actual == X: # Si el jugador es X definimos el peor valor para X en este caso -infinto ya que X maximiza
        mejor_valor = -math.inf
        mejor_jugada = None # Aún no sabemos la mejor jugada por eso la inicializamos en None


        for accion in actions(board): # Recorremos las acciones posibles 
            resultado = result(board, accion)   # Una vez tenemos las acciones posibles checkeamos los resultados que se darán (futuros estados)
            valor = valor_min(resultado) # Valor sera igual al resultado con el minimo valor

            if valor > mejor_valor:  # Si el valor (minimo) es mayor que el mejor valor (-infinto) el valor se convierte en la mejor opcion
                mejor_valor = valor 
                mejor_jugada = accion # Al localizar el mejor valor para maximizar esa accion se convierte en la mejor
    
        return mejor_jugada # Devolvemos la mejor accion

    else:

        mejor_valor = math.inf # Calculamos el mejor para O y definimos el peor valor para su caso el MAX valor 
        mejor_jugada = None

        for accion in actions(board):  # Recorremos las acciones posibles
            resultado = result(board, accion)   # Una vez tenemos las acciones posibles checkeamos los resultados que se darán (futuros estados)
            valor = valor_max(resultado)  # Valor sera igual al resultado con el minimo valor

            if valor < mejor_valor: # Si el valor (minimo) es mayor que el mejor valor (-infinto) el valor se convierte en la mejor opcion
                mejor_valor = valor 
                mejor_jugada = accion  # Al localizar el mejor valor para maximizar esa accion se convierte en la mejor


        return mejor_jugada # Devolvemos la mejor accion

def valor_max(board): 
    if terminal(board):
        return utility(board) # Si el juego ha terminado devuelve el valor exacto del estado del tablero
    
    peor_valorX = -math.inf # Peor valor posible para X

    for accion in actions(board): 
        tablero_simulado = result(board, accion) # Simulacion de acciones en los estados
        valor = valor_min(tablero_simulado) # Extraemos el peor valor posible para X
        peor_valorX = max(peor_valorX, valor) # Actualizamos el mejor valor que X puede asegurarse comparando todos los futuros posibles

    return peor_valorX # Devolvemos el por valor siento el mejor ya que cogemos el MAX

def valor_min(board):
    if terminal(board):
        return utility(board)
    
    peor_valorO = math.inf

    for accion in actions(board):
        tablero_simulado = result(board, accion)
        valor = valor_max(tablero_simulado)
        peor_valorO = min(peor_valorO, valor)
    
    return peor_valorO


