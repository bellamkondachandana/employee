from models import Student

def insert_student(db, student):

    total = (
        student.html +
        student.css +
        student.javascript +
        student.python +
        student.react
    )

    avg = total / 5

    if avg >= 70:
        grade = "A"
    elif avg >= 60:
        grade = "B"
    elif avg >= 50:
        grade = "C"
    elif avg >= 40:
        grade = "D"
    else:
        grade = "No Grade"

    if (
        student.html > 35 and
        student.css > 35 and
        student.javascript > 35 and
        student.python > 35 and
        student.react > 35
    ):
        result = "Pass"
    else:
        result = "Fail"

    new_student = Student(
        name=student.name,
        html=student.html,
        css=student.css,
        javascript=student.javascript,
        python=student.python,
        react=student.react,
        total=total,
        avg=avg,
        grade=grade,
        result=result
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


def get_all_students(db):
    return db.query(Student).all()


def get_student(db, sid):
    return db.query(Student).filter(Student.sid == sid).first()