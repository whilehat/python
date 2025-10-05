
import socket
import pickle

class Board:
    def __init__(self, size):
        self.size = size
        self.grid = [[" " for _ in range(size)] for _ in range(size)]

    def print_board(self):
        for i in range(self.size):
            print(" " + " | ".join(self.grid[i]))
            if i < self.size - 1:
                print("---+" * (self.size - 1) + "---")

    def make_move(self, move, symbol):
        move -= 1
        row, col = divmod(move, self.size)
        if self.grid[row][col] == " ":
            self.grid[row][col] = symbol
            return True
        return False

    def check_winner(self):
        n = self.size
        b = self.grid

       
        for i in range(n):
            if b[i][0] != " " and all(b[i][j] == b[i][0] for j in range(n)):
                return b[i][0]
            if b[0][i] != " " and all(b[j][i] == b[0][i] for j in range(n)):
                return b[0][i]

       
        if b[0][0] != " " and all(b[i][i] == b[0][0] for i in range(n)):
            return b[0][0]
        if b[0][n - 1] != " " and all(b[i][n - 1 - i] == b[0][n - 1] for i in range(n)):
            return b[0][n - 1]
        return None



HOST = "0.0.0.0"   
PORT = 9999

server_socket = socket.socket()
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print("Waiting for Player 2 to connect...")

conn, addr = server_socket.accept()
print("Player 2 connected from", addr)

board = Board(3)

while True:
    board.print_board()
    move = int(input(f"Player 1 (X), enter your move (1-{board.size * board.size}): "))
    while not board.make_move(move, "X"):
        move = int(input("Invalid move! Try again: "))

    conn.send(pickle.dumps(board))
    winner = board.check_winner()
    if winner:
        board.print_board()
        print(f"Player {'1' if winner == 'X' else '2'} Wins!")
        break
    elif all(cell != " " for row in board.grid for cell in row):
        board.print_board()
        print("It's a Draw!")
        break

 
    data = conn.recv(4096)
    if not data:
        break
    board = pickle.loads(data)

    winner = board.check_winner()
    if winner:
        board.print_board()
        print(f"Player {'1' if winner == 'X' else '2'} Wins!")
        break
    elif all(cell != " " for row in board.grid for cell in row):
        board.print_board()
        print("It's a Draw!")
        break

conn.close()
server_socket.close()
