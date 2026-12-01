

class Student():
    def __init__(self, id, name, grades, attendance):
        self.id = id
        self.name = name
        self.grades = grades
        self.attendance = attendance

    def to_row(self):
        return [self.id,
                self.name,
                *self.grades,
                self.attendance]
