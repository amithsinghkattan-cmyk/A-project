from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage (A list of dictionaries)
# In a real app, this would be a SQL database
students = [
    {"name": "Sample Student", "attendance": 95, "marks": 450, "status": "Passing"}
]

@app.route('/')
def index():
    # This sends the student list to your HTML file
    return render_template('index.html', students=students)

@app.route('/add_student', methods=['POST'])
def add_student():
    # Get data from the HTML form
    name = request.form.get('name')
    attendance = request.form.get('attendance')
    marks = request.form.get('marks')
    
    # Simple logic to determine status
    status = "Passing" if int(marks) > 200 else "Failing"

    # Create a new record and add it to our list
    new_student = {
        "name": name,
        "attendance": attendance,
        "marks": marks,
        "status": status
    }
    students.append(new_student)
    
    # Go back to the main page to see the updated table
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)