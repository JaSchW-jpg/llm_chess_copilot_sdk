"""Entry point for llm_chess_copilot_sdk."""

from chess_engine import ChessEngine
from llm_client import LLMClient


def main():
    engine = ChessEngine()
    llm = LLMClient()

    print("Welcome to LLM Chess Copilot SDK!")
    print("Type 'help' for assistance, 'quit' to exit.\n")

    while not engine.is_game_over():
        engine.print_board()
        move_input = input("Your move (e.g. e2e4): ").strip()

        if move_input.lower() == "quit":
            print("Thanks for playing!")
            break
        if move_input.lower() == "help":
            hint = llm.get_move_suggestion(engine.get_fen())
            print(f"Suggestion: {hint}\n")
            continue

        success = engine.make_move(move_input)
        if not success:
            print("Invalid move. Try again.\n")
            continue

        commentary = llm.get_commentary(engine.get_fen(), move_input)
        print(f"Commentary: {commentary}\n")

    engine.print_board()
    print("Game over:", engine.result())


if __name__ == "__main__":
    main()
