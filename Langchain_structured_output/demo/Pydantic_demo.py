'''
Basic Example
Default Values
Optional Fields
Coerce (Implicit type conversion)
Builtin Validation
Field Function -> default values, constraints, descriptions, regex expressions.
Return pydantic object -> convert to json/dict
'''

from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str
    age: int = 18               # Default values
    grade: Optional[str]        # Optional Fields
    email: Optional[EmailStr]   # Builtin Validation
    cgpa: Optional[float] = Field(default=5.0, ge=0.0, le=10.0, description="CGPA should be between 0.0 and 4.0")  # Field Function -> default values, constraints, descriptions

studentDict = {'name': 'Alias'}
studentDict2 = {'age': '30', 'name': 'John'}    # Coerce (Implicit type conversion)
studentDict3 = {'name': 'Alice', 'email': 'prashant@ax.google.com'}  # Builtin Validation
student_obj = Student(**studentDict)
student_obj2 = Student(**studentDict2)
student_obj3 = Student(**studentDict3)
student_obj4 = Student(**studentDict3)

print(student_obj)
print(type(student_obj))

print(student_obj2)

print(student_obj3)

print(student_obj4.cgpa)

print(type(student_obj.dict()))   # Convert to dictionary
print(type(student_obj.json()))   # Convert to JSON