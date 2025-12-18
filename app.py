#This is your library
from flask import Flask, render_template, request, redirect 
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
#This initates the flask app
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
app.config['SECRET_KEY'] = 'thisisasecretkey' 
db=SQLAlchemy(app)

class Todo(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    content=db.Column(db.String(200), nullable=False)
    date_created=db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return '<Task %r>' % self.id
#we are telling lfask wehre to go for home page
@app.route('/',methods=['GET'])
def index():
    todos=Todo.query.all()
    return render_template('index.html',todos=todos)
#We arew twlling flask where to go for add page
@app.route('/app', methods=['POST'])
def add():
    todo_content=request.form['content']
    new_todo=Todo(content=todo_content)
    db.session.add(new_todo)
    db.session.commit()
    return redirect('/')
#We are telling flask where to go for delete page

if __name__ == "__main__":
    app.run(debug=True)


