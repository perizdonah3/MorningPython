#Class is a blueprint of an object.
#Object is an instance of a class.

class student:
    name = "Joy"
    age =24
    gender ="Female"
    course ="MIT"
    weightvalue= 87
    #Behaviour/Functions

    def study(self):
        print("student is studying")

student1 = student() #Creating an object
student1.study()
print(student1 .name)


student2 = student()
student2.study()
print(student2 .name)



student3 =student()
student3.study()
print(student3 .name)
