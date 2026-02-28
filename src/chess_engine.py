"""Chess engine wrapper using python-chess."""

import chess


class ChessEngine:
    """Wraps python-chess Board to provide a simple game interface."""

    def __init__(self):
        self.board = chess.Board()

    def make_move(self, move_uci: str) -> bool:
        """Attempt a move in UCI notation (e.g. 'e2e4'). Returns True on success."""
        try:
            move = chess.Move.from_uci(move_uci)
            if move in self.board.legal_moves:
                self.board.push(move)
                return True
        except ValueError:
            pass
        return False

    def get_fen(self) -> str:
        """Return the current board state as a FEN string."""
        return self.board.fen()

    def is_game_over(self) -> bool:
        return self.board.is_game_over()

    def result(self) -> str:
        return self.board.result()

    def print_board(self):
        print(self.board)
        print()
