class person:
    def __init__(self,name,idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print("name:",self.name)
        print("idnumber:", self.idnumber)

class employee(person):
    def __init__(self,name,idnumber,salary,post):
        self.salary = salary
        self.post = post
        person.__init__(self,name,idnumber)
a = employee("Jack", 384788, 2000, "engineer")
a.display()