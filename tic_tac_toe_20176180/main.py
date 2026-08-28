from src import Board, Player, win_check

board = Board()

player1 = Player("X", board)
player2 = Player("O", board)
players = [player1, player2]

game_over = False
while not game_over:
    for player in players:
        row, column = player.get_move()
        board.update_board(row, column, player.symbol)
        board.show_board()
        if win_check(board):
            game_over = True
            break