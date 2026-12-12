import datetime

class FutureStudent:

    def __init__(self, name, citizenship):
        self.name = name
        self.exam_results = None
        self.date_of_birth = None
        self.citizenship = citizenship
        self.education = ""
    
    def submit_app(self, university, program):
        app = App(self, university, program)
        university.future_student_apps.append(app)
        print(f"{self} applied to {university}.")
    
    def ask_about_status(self, university):
        pass
       
    def __str__(self): 
        return f"{self.name} from {self.citizenship}" 

class App: 
    
    def __init__(self, student, university, program):
        self.student = student
        self.university = university
        self.program = program
        self.__apply_datetime = datetime.datetime.now()

class University:

    def __init__(self, name, country, city):
        self.name = name
        self.country = country
        self.city = city
        self.future_student_apps = []
        
    def __str__(self):
        return f"{self.name}, {self.city}, {self.country}"
        
    def how_many_apps(self):
        return len(self.future_student_apps)

    def __iadd__(self, st):
       st.submit_app(self, "")
   
# somewhere else ============================

student1 = FutureStudent("Mikhail", "Russian Federation")
student2 = FutureStudent("Diego", "Peru")
print(student1)
print(student2)
univer = University("Kazan Federal University", "Kazan", "Russia")
print(univer)

student1.submit_app(univer, "Software Engineering")
student2.submit_app(univer, "Software Engineering")
print("Apps Number: " +str(univer.how_many_apps()))


app = App(student1, univer, "Chemistry")
# print(app.__apply_datetime)
print(app._App__apply_datetime)
app._App__apply_datetime = datetime.datetime(2026, 7, 10)
print(app._App__apply_datetime)

student3 = FutureStudent("Albert", "Spain")
univer += student3