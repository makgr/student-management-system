# Student Management System

Python OOP assignment (Django Batch-14, Module 4).

## Run

```
python main.py
```

## OOP concepts used

| Concept | Where |
|---|---|
| Class & Object | `Student`, `UndergraduateStudent`, `GraduateStudent`; objects created in `__main__` |
| Attributes | name, student_id, email, age, department, semester, research_topic |
| Methods | `display_info()`, `calculate_result()`, `get_student_type()`, `add_marks()` |
| Inheritance | `UndergraduateStudent(Student)`, `GraduateStudent(Student)` |
| Polymorphism | Loop calling `display_info()` on different student objects |
| Method Overriding | `get_student_type()` in both children, `calculate_result()` in `GraduateStudent` |
| Method Overloading | `add_marks(*marks)`, `display_info(show_marks=False, **extra)`, `calculate_result(pass_mark=40)` |
| Encapsulation | Private `__email` and `__marks` with getter/setter |
