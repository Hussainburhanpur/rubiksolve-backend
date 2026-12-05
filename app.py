from flask import Flask, request, jsonify
from flask_cors import CORS
import kociemba
from validator import validate_cube

print("VALIDATOR LOADED FROM:", validate_cube.__code__.co_filename)

app = Flask(__name__)
CORS(app)


@app.get("/")
def home():
    return jsonify({
        "message": "RubikSolve Backend Running"
    })


@app.get("/health")
def health():
    return jsonify({
        "status": "ok"
    })


@app.post("/solve")
def solve():
    data = request.get_json()

    if not data or "cube" not in data:
        return jsonify({
            "error": "Cube string missing"
        }), 400

    cube = data["cube"]
    print("RECEIVED CUBE:", cube)
    print("U FACE:", cube[0:9])
    print("R FACE:", cube[9:18])
    valid, message = validate_cube(cube)
    print("VALIDATION RESULT:", valid, "| MESSAGE:", message)

    if not valid:
        return jsonify({
        "error": message
    }), 400

    try:
        SOLVED = "UUUUUUUUURRRRRRRRRFFFFFFFFFDDDDDDDDDLLLLLLLLLBBBBBBBBB"

        if cube == SOLVED:
            return jsonify({
        "solution": ""
    })
        solution = kociemba.solve(cube)

        return jsonify({
            "solution": solution
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5001,
        debug=True,
    )