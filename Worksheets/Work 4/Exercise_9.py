board = {
    # White pieces
    ("a", 1): ("rook", "white"),
    ("d", 1): ("queen", "white"),
    ("e", 1): ("king", "white"),
    ("f", 1): ("bishop", "white"),
    ("h", 1): ("rook", "white"),
    ("a", 2): ("pawn", "white"),
    ("b", 2): ("pawn", "white"),
    ("c", 2): ("pawn", "white"),
    ("e", 2): ("pawn", "white"),
    ("f", 2): ("pawn", "white"),
    ("g", 2): ("pawn", "white"),
    ("h", 2): ("pawn", "white"),
    ("c", 3): ("knight", "white"),
    ("f", 3): ("knight", "white"),
    ("d", 4): ("pawn", "white"),
    ("h", 4): ("bishop", "white"),

    # Black pieces
    ("a", 8): ("rook", "black"),
    ("d", 8): ("queen", "black"),
    ("e", 8): ("king", "black"),
    ("f", 8): ("bishop", "black"),
    ("g", 8): ("knight", "black"),
    ("h", 8): ("rook", "black"),
    ("a", 7): ("pawn", "black"),
    ("b", 7): ("pawn", "black"),
    ("d", 7): ("knight", "black"),
    ("e", 7): ("pawn", "black"),
    ("f", 7): ("pawn", "black"),
    ("g", 7): ("pawn", "black"),
    ("c", 6): ("pawn", "black"),
    ("d", 6): ("pawn", "black"),
    ("e", 6): ("bishop", "black"),
    ("h", 6): ("pawn", "black"),
}

print(board[("e", 8)])
print(board[("h", 4)])
print(board.get(("e", 5)))
print(len(board))