#use 'python -m unittest tests/horizontal_win_test.py' to run file
import unittest
from src import Board, win_check

class TestHorizontalWin(unittest.TestCase):
    def test_horizontal_win(self):
        board = Board()

        board.update_board(0, 0, "O")
        board.update_board(0, 1, "O")
        board.update_board(0, 2, "O")

        self.assertTrue(win_check(board))

if __name__ == "__main__":
    unittest.main()