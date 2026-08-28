class Player:
    def __init__(self, symbol, board):
        self.symbol = symbol
        self.board = board

    def get_move(self):
        while True:
            #Retrieves player input
            move = input("Next move for player " + self.symbol + " (0-8): ")

            #Checks if move is valid
            if move.isdigit() and 0 <= int(move) <= 8:
                row, column = self.board.board_location(int(move))
                if self.board.board[row][column] == self.board.empty:
                    return row, column
                
            print("Invalid move, try again.")