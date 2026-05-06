from flask import Flask, request, jsonify
from flask_cors import CORS

# Local Database
tasks = [
    {"id": 1, "title": "Learn Flask Basics", "done": True},
    {"id": 2, "title": "Build a Backend API", "done": False}
]

# Create flask app 
app = Flask(__name__)
CORS(app)

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    new_task = {
        'id': len(tasks)+1,
        'title': request.json.get('title'),
        'done': False
    }
    tasks.append(new_task)
    return jsonify(tasks), 201

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def remove_task(task_id):
    global tasks
    tasks = [t for t in tasks if t['id'] != task_id]
    return jsonify({"result": True, "message": 'Task Deleted!'}), 200

if __name__ == '__main__':
    app.run(
        debug=True,
        port=8080
    )
