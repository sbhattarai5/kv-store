from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/get', methods=['GET'])
def get():
    key = request.args.get('key')
    if not key:
        return jsonify({"error": "key not provided"}), 400
    return jsonify({"message": f"you asked for the key: {key}!"})

@app.route('/put', methods=['POST'])
def put():
    req = request.get_json()
    if not req or 'key' not in req or 'value' not in req:
        return jsonify({"error": "Invalid input, need json with key and value"}), 400
    key = req['key']
    val = req['value']
    return jsonify({"you_sent key and value": key + ' ' + val})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
