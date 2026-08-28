def win_check(board):
    #Checks for horizontal win
    for row in board.board:
        if row[0] == row[1] == row[2] != board.empty:
            print("Player", row[0], "wins!")
            return True
    #Checks for a vertical win
    for column in range(3):
        if (board.board[0][column] == board.board[1][column] == board.board[2][column] != board.empty):
            print("Player", board.board[0][column], "wins!")
            return True
    #Checks for a positive diagonal win
    if (board.board[0][0] == board.board[1][1] == board.board[2][2] != board.empty):
        print("Player", board.board[0][0], "wins!")
        return True
    #Checks for negative diagonal win
    if (board.board[0][2] == board.board[1][1] == board.board[2][0] != board.empty):
        print("Player", board.board[0][2], "wins!")
        return True
    #Checks for a tie
    if sum(row.count(board.empty) for row in board.board) == 0:
        print("It's a tie!")
        return True
    return False