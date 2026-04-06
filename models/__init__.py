from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

# db instance will be set by app.py
db=SQLAlchemy()


class User(db.Model):
    __tablename__='user'
    id=db.Column(db.Integer,primary_key=True)
    email=db.Column(db.String(100),unique=True)
    username=db.Column(db.String(30),unique=True)
    password=db.Column(db.String(300))
    role=db.Column(db.String(20)) 
    created_at = db.Column(db.DateTime,default=datetime.utcnow)

    def __repr__(self):
        return f'<User {self.username} ({self.role})>'
        

class Course(db.Model):
    __tablename__='course'
    id=db.Column(db.Integer,primary_key=True)
    title=db.Column(db.String(100))
    description=db.Column(db.Text,nullable=True)
    teacher_id=db.Column(db.Integer,db.ForeignKey('user.id'))    
    created_at = db.Column(db.DateTime,default=datetime.utcnow)
    status=db.Column(db.String(30),default='draft')

    # Relationship : course belongs to one teacher(user with role-teacher)
    teacher =db.relationship('User',backref='courses')


    def __repr__(self):
        return f'<Course {self.title}>'


class Enrollment(db.Model):
    __tablename__='enrollment'
    id=db.Column(db.Integer,primary_key=True)

    user_id=db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    course_id=db.Column(db.Integer,db.ForeignKey('course.id'),nullable=False)
    status=db.Column(db.String(30),default='pending')
    created_at = db.Column(db.DateTime,default=datetime.utcnow)        
    
    user=db.relationship('User',backref='enrollments')
    course=db.relationship('Course',backref='enrollments')

    def __repr__(self):
        return f'<Enrollment user={self.user_id} course={self.course_id} {self.status}'


class Video(db.Model):
    __tablename__='video'

    id = db.Column(db.Integer,primary_key=True) 
    course_id = db.Column(db.Integer,db.ForeignKey('course.id'),nullable=False)
    title = db.Column(db.String(200),nullable=False) 
    file_path = db.Column(db.String(200),nullable=False)
    order = db.Column(db.Integer,default=0)
    created_at = db.Column(db.DateTime,default=datetime.utcnow)

    course = db.relationship('Course',backref='videos')
    
    def __repr__(self):
        return f'<Video {self.title}> '
    

class Note(db.Model):
    __tablename__='note'

    id = db.Column(db.Integer,primary_key=True) 
    course_id = db.Column(db.Integer,db.ForeignKey('course.id'),nullable=False)
    title = db.Column(db.String(300),nullable=False) 
    file_path = db.Column(db.String(800),nullable=False)
    order = db.Column(db.Integer,default=0)
    created_at = db.Column(db.DateTime,default=datetime.utcnow)

    course = db.relationship('Course',backref='notes')
    
    def __repr__(self):
        return f'<Note {self.title}> '    

class MCQ(db.Model):
    __tablename__='mcq'

    id = db.Column(db.Integer,primary_key=True) 
    course_id = db.Column(db.Integer,db.ForeignKey('course.id'),nullable=False)
    question_text = db.Column(db.Text,nullable=False)
    option_a = db.Column(db.String(500),nullable=False)
    option_b = db.Column(db.String(500),nullable=False)
    option_c = db.Column(db.String(500),nullable=False)
    option_d = db.Column(db.String(500),nullable=False)
    correct_answer = db.Column(db.String(50),nullable=False)
    marks = db.Column(db.Integer,default=1)
    created_at = db.Column(db.DateTime,default=datetime.utcnow)

    course = db.relationship('Course',backref='mcqs')
    
    def __repr__(self):
        return f'<MCQ {self.question_text[:50]}>'    

class MCQAttempt(db.Model):
    __tablename__='mcq_attempt'

    id = db.Column(db.Integer,primary_key=True) 
    user_id = db.Column(db.Integer,db.ForeignKey('user.id'),nullable=False)
    mcq_id = db.Column(db.Integer,db.ForeignKey('mcq.id'),nullable=False)
    selected_answer = db.Column(db.String(10),nullable=False)
    score = db.Column(db.Integer,default=0)
    attempted_at = db.Column(db.DateTime,default=datetime.utcnow)

    user = db.relationship('User',backref='mcq_attempt')
    mcq = db.relationship('MCQ',backref='attempt')
    
    def __repr__(self):
        return f'<MCQAttempt user={self.user_id} mcq={self.mcq_id} score={self.score}> '

