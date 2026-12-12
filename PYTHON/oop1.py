
class Demo:
    def accept(self):
        self.rno = int(input("Enter roll number: "))
        self.name = input("Enter name: ")
        self.sub1 = int(input("Enter marks of Maths: "))
        self.sub2 = int(input("Enter marks of Science: "))
        self.sub3 = int(input("Enter marks of English: "))

    def calculation(self):
        self.total = self.sub1 + self.sub2 + self.sub3
        self.percentage = self.total / 3

    def show(self):
        print("\n----- Student Details -----")
        print("Roll Number:", self.rno)
        print("Name:", self.name)
        print("Maths:", self.sub1)
        print("Science:", self.sub2)
        print("English:", self.sub3)
        print("Total:", self.total)
        print("Percentage:", self.percentage, "%")


lststudent = []

while True:
    d1 = Demo()

    d1.accept()
    d1.calculation()

    lststudent.append(d1)

    c = input("Do you want to add more students? Press 1 for Yes: ")

    if c != '1':
        break

print("\n========== ALL STUDENTS ==========")

for s in lststudent:
    s.show()
    print("==================================")
