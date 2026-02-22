from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# La lista de tareas se queda aquí directamente
tasks_db = [
    {"task": "Learn Python logic", "status": "In Progress"},
    {"task": "Fix Flask rendering", "status": "Pending"}
]

@app.route('/')
def home():
    # Enviamos la lista 'tasks_db' a la variable 'tasks' del HTML
    return render_template('index.html', tasks=tasks_db)

@app.route('/add', methods=['POST'])
def add():
    task_name = request.form.get('task_name')
    if task_name:
        tasks_db.append({"task": task_name, "status": "Pending"})
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5000)