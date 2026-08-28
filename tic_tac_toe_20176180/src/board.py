class Board:
    empty = " "

    def __init__(self):
        #Sets up board
        self.board = [
            [" ", " ", " "],
            [" ", " ", " "],
            [" ", " ", " "]
        ]

    def board_location(self, move):
        #Converts move to board location
        board_positions = [
            (0, 0), (0, 1), (0, 2),
            (1, 0), (1, 1), (1, 2),
            (2, 0), (2, 1), (2, 2)
        ]
        return board_positions[move]

    def show_board(self):
        #Displays board
        print(self.board[0][0], "|", self.board[0][1], "|", self.board[0][2])
        print("---------")
        print(self.board[1][0], "|", self.board[1][1], "|", self.board[1][2])
        print("---------")
        print(self.board[2][0], "|", self.board[2][1], "|", self.board[2][2])
        print()

    def update_board(self, row, column, player):
        self.board[row][column] = player