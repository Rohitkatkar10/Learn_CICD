from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory data store
tasks = [
    {"id": 1, "title": "Learn Flask", "done": False},
    {"id": 2, "title": "Write unit tests", "done": False}
]

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy"}), 200
    
@app.route("/health_pro", methods=["GET"])
def health_pro_check():
    return jsonify({"status": "Pro endpoint is healthy"}), 200
    

@app.route("/health_pro_max", methods=["GET"])
def health_pro_max_check():
    return jsonify({"status": "Pro max endpoint is healthy"}), 200

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify({"tasks": tasks}), 200

@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or "title" not in data or not data["title"].strip():
        return jsonify({"error": "Task title is required"}), 400

    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"].strip(),
        "done": False
    }
    tasks.append(new_task)
    return jsonify(new_task), 201

if __name__ == "__main__":
    app.run(debug=True)