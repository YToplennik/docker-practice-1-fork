from flask import Flask, request, jsonify

app = Flask(__name__)
scores = []  # [{"player": ..., "game": ..., "score": ...}, ...]

@app.route('/scores', methods=['POST'])
def add_score():
    data = request.get_json()
    scores.append({
        "player": data['player'],
        "game": data['game'],
        "score": data['score']
    })
    return jsonify({"status": "ok"}), 201

@app.route('/scores/top', methods=['GET'])
def get_top():
    game = request.args.get('game')
    limit = int(request.args.get('limit', 10))
    filtered = [s for s in scores if s['game'] == game]
    top = sorted(filtered, key=lambda x: x['score'], reverse=True)[:limit]
    return jsonify(top)

@app.route('/scores/player/<name>', methods=['GET'])
def get_player_scores(name):
    player_scores = [s for s in scores if s['player'] == name]
    return jsonify(player_scores)