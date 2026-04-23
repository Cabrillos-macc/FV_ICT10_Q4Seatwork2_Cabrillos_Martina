from pyscript import display, document
import numpy as np

#This will serve as my base class as it holds the initial data or info needed. It locates the data to the 'classmate'. 
class Classmate:
    def __init__(self, name, section, subject):
        self.name = name
        self.section = section
        self.subject = subject

    def introduce(self):
        return f"{self.name} | {self.section} | {self.subject}"

#I used child class here in order to inherit / share attributes and data from the parent class.
#I will utilize this code in my final project but for this seatwork, I will not be using this for now.  
class HonorStudent(Classmate):
    def __init__(self, name, section, subject, honor_level):
        super().__init__(name, section, subject)
        self.honor_level = honor_level

    def introduce(self):
        return f"{self.name} | {self.section} | {self.subject} | ⭐ {self.honor_level}"

#This is a system class that holds NUMPY in order to collect further data from the users input in my html. 
class ClassmateSystem:
    def __init__(self):
        self.data = []

    #This create objects.
    def add_classmate(self, student):
        self.data.append(student)

    #I displayed this through the OOP method (organizes the code into classes and units).
    def get_all(self):
        return [student.introduce() for student in self.data]

    #This locates it back to the numpy to store the data needed for the next functions. 
    def to_numpy(self):
        return np.array([
            [
                student.name,
                student.section,
                student.subject,
                getattr(student, "honor_level", "None")
            ]
            for student in self.data
        ])


#This creates a system
system = ClassmateSystem()

#Created objects for better function. 
system.add_classmate(Classmate("Andes, Jake", "10-Topaz", "Pysical Education"))
system.add_classmate(Classmate("Ayala, Fil", "10-Topaz", "Social Studiess"))
system.add_classmate(Classmate("Daed, Mary", "10-Topaz", "Pysical Education"))
system.add_classmate(Classmate("Damondamon, Gaby", "10-Topaz", "Social Studies"))
system.add_classmate(Classmate("De Jesus, Mike", "10-Topaz", "Physical Education"))

#Generates the final output through the collected information from the functions above. 
print("CLASSMATE LIST (OOP OUTPUT)")
for c in system.get_all():
    print(c)

print("NUMPY ARRAY OUTPUT")
print(system.to_numpy())