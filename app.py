from flask import Flask, render_template
from config import Config
from models import db,Task
from flask import request, redirect, url_for,flash
app = Flask(__name__)

app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    tasks = Task.query.all()
    return render_template('index.html',tasks=tasks)

@app.route('/create', methods=['GET', 'POST'])
def create_task():
    if request.method == 'POST':
        # Get data from the form
        title = request.form['title']
        description = request.form['description']
        due_date = request.form['due_date']

        # Create a new Task object
        new_task = Task(title=title, description=description, due_date=due_date)

        # Save to database
        db.session.add(new_task)
        db.session.commit()
        flash('✅ Task added successfully!', 'success')
        return redirect(url_for('index'))  # Redirect back to task list
    return render_template('create_task.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_task(id):
    task = Task.query.get_or_404(id)  # Fetch task or return 404 if not found

    if request.method == 'POST':
        task.title = request.form['title']
        task.description = request.form['description']
        task.due_date = request.form['due_date']
        task.status = request.form['status']

        db.session.commit()  # Save changes
        flash('✅ Task updated successfully!', 'info') 
        return redirect(url_for('index'))

    return render_template('edit_task.html', task=task)

@app.route('/delete/<int:id>')
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    flash('🗑️ Task deleted successfully!', 'danger')    
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)


