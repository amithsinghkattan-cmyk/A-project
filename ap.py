from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Your list to store students
students = [
    {"name": "Sample Student", "attendance": 95, "marks": 450, "status": "Passing"}
]

@app.route('/')
def index():
    # IMPORTANT: Change this to 'ap.html'
    return render_template('ap.html', students=students)

@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get('name')
    attendance = request.form.get('attendance')
    marks = request.form.get('marks')
    
    status = "Passing" if int(marks) > 200 else "Failing"

    new_student = {
        "name": name,
        "attendance": attendance,
        "marks": marks,
        "status": status
    }
    students.append(new_student)
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)