import random
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    """Serves the main HTML page of the game."""
    return render_template('index.html')

def get_game_result(user1_choice, user2_choice):
    """
    Determines the winner between two players.
    Returns a dictionary with the result and winner.
    """
    choices = ['rock', 'paper', 'scissor']
    
    try:
        p1 = int(user1_choice)
        p2 = int(user2_choice)
    except (ValueError, TypeError):
        return {"error": "Invalid input."}

    # Determine winner logic
    if p1 == p2:
        result = "It's a Draw!"
        winner = 0  # 0 for a draw
    elif (p1 == 0 and p2 == 2) or \
         (p1 == 1 and p2 == 0) or \
         (p1 == 2 and p2 == 1):
        result = "Player 1 Wins this round!"
        winner = 1  # Player 1 wins
    else:
        result = "Player 2 Wins this round!"
        winner = 2  # Player 2 wins
        
    return {
        "player_1_choice": choices[p1],
        "player_2_choice": choices[p2],
        "result": result,
        "winner": winner
    }

@app.route('/play', methods=['POST'])
def play_game():
    """
    API endpoint to handle a game round.
    Expects JSON with player choices and returns the outcome.
    """
    data = request.get_json()
    player1_choice = data.get('choice1')
    player2_choice = data.get('choice2')
    
    if player1_choice is None or player2_choice is None:
        return jsonify({"error": "Missing player choices"}), 400
        
    game_outcome = get_game_result(player1_choice, player2_choice)
    return jsonify(game_outcome)

if __name__ == '__main__':
    # This line starts the Flask development server
    app.run(debug=True)