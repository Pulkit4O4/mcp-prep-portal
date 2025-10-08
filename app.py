from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
import random

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///scores.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Score(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    value = db.Column(db.Integer)
    total = db.Column(db.Integer)

with app.app_context():
    db.create_all()

questions = [
    {
        "id": 0,
        "q": "What does OOP stand for?",
        "options": ["Object-Oriented Programming", "Open Office Protocol", "Online Operation Process"],
        "ans": "Object-Oriented Programming"
    },
    {
        "id": 1,
        "q": "Which file extension is for Python files?",
        "options": [".java", ".py", ".c"],
        "ans": ".py"
    },
    {
        "id": 2,
        "q": "Which SQL command fetches data?",
        "options": ["SELECT", "UPDATE", "DELETE"],
        "ans": "SELECT"
    },
    {
        "id": 3,
        "q": "Which keyword starts a function in Python?",
        "options": ["fun", "def", "func"],
        "ans": "def"
    }
]

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/quiz')
def quiz():
    shuffled_questions = questions.copy()
    random.shuffle(shuffled_questions)
    return render_template('quiz.html', questions=shuffled_questions)

@app.route('/result', methods=['POST'])
def result():
    score_val = 0
    for q in questions:
        chosen = request.form.get(f"q{q['id']}")
        if chosen == q['ans']:
            score_val += 1

    new_score = Score(value=score_val, total=len(questions))
    db.session.add(new_score)
    db.session.commit()

    return render_template('result.html', score=score_val, total=len(questions))

@app.route('/scores')
def scores():
    all_scores = Score.query.order_by(Score.id.desc()).all()
    return render_template('scores.html', scores=all_scores)

if __name__ == '__main__':
    app.run(debug=True)
