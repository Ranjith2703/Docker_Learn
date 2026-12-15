
from flask import Flask, request, session, render_template_string
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

HTML = """
<html>
<head>
    <title>X/O Game</title>
    <style>
        body {
            background: #141824;
            color: white;
            text-align: center;
            font-family: Arial;
        }
        .board {
            display: grid;
            grid-template-columns: repeat(3, 100px);
            gap: 10px;
            justify-content: center;
        }
        .cell {
            width: 100px;
            height: 100px;
            font-size: 45px;
            background: #253047;
            color: cyan;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }
        .reset {
            margin: 20px;
            padding: 12px 25px;
            background: cyan;
            border: none;
            border-radius: 8px;
            cursor: pointer;
        }
    </style>
</head>
<body>

    <h1>Tic-Tac-Toe</h1>
    <h2>{{ status }}</h2>

    <form method="POST">
        <div class="board">
            {% for cell in board %}
                <button class="cell"
                        name="move"
                        value="{{ loop.index0 }}"
                        {% if cell or finished %}disabled{% endif %}>
                    {{ cell }}
                </button>
            {% endfor %}
        </div>

        <button class="reset" name="reset">New Game</button>
    </form>

</body>
</html>
"""

wins = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def check_winner(board):
    for a, b, c in wins:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


@app.route("/", methods=["GET", "POST"])
def game():

    board = session.get("board", [""] * 9)
    turn = session.get("turn", "X")

    if request.method == "POST":

        if "reset" in request.form:
            board = [""] * 9
            turn = "X"

        elif "move" in request.form:
            i = request.form.get("move", type=int)

            if i is not None and 0 <= i < 9:
                if not board[i] and not check_winner(board):
                    board[i] = turn
                    turn = "O" if turn == "X" else "X"

    winner = check_winner(board)
    finished = bool(winner) or all(board)

    if winner:
        status = f"Player {winner} Wins!"
    elif all(board):
        status = "Match Draw!"
    else:
        status = f"Player {turn}'s Turn"

    session["board"] = board
    session["turn"] = turn

    return render_template_string(
        HTML, board=board,
        status=status, finished=finished
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
