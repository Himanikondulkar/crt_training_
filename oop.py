class student:
    #data/fields/attributes/properties/state ->  (variable/)
    course = "Python"
    fees = 5000
    id = 1001
    status = True

     #behavior/methods/Action -> member function

     #def student():
     #    pass

    def button(self):
        self.status = not self.status
        print(self.status)

c1= student()
c2= student()
c3= student()
c4= student()


print(c1.course)
#print(c1.button())
print(c2.status)


