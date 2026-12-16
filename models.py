from sqlalchemy import Column, Integer, String, Float
from database import Base

class Student(Base):
    __tablename__ = "student_marks"

    sid = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    html = Column(Integer)
    css = Column(Integer)
    javascript = Column(Integer)
    python = Column(Integer)
    react = Column(Integer)
    total = Column(Integer)
    avg = Column(Float)
    grade = Column(String(5))
    result = Column(String(10))