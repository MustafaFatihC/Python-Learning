# def sayHello():
#     print("Hello!")

# def addNumber(a,b):
#     return a+b

# sayHello()
# #* print(type(sayHello()))
# result = addNumber(10, 20)
# print(result)

# try:
#     number = int(input("Please enter a number:"))
#     print(number)
# except ValueError :
#     print("Please enter true type")


# * List oluşturma
# numbers = [10, 20, 30, 40]

# * Dict oluşturma
# students = {
#     "Ahmet": 80,
#     "Mehmet": 90
# }
# students["Ali"] = 100
# # print(students["Ahmet"])
# print(students["Ali"])
# print(students.keys())

#! Döngüler
# for name,grade in students.items():
#     print(name,grade)



# for i in range(5):
#     print(i)

# for i in range(0,21,2):
#     print(i)


# isimler = ["Ahmet", "Mehmet", "Ali", "Mustafa"]

# for isim in isimler:
#     print(isim)

#! Class oluşturma

# class Student :
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def show_information(self):
#         print(f"İsim: {self.name}")
#         print(f"Yaş: {self.age}")

# student1 = Student("Fatih",19)
# student1.show_information()


#! Kapsülleme

# class BankAccount:

#     def __init__(self, balance):
#         self.__balance = balance

#     @property
#     def balance(self):
#         return self.__balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount


# account = BankAccount(1000)

# account.deposit(500)

# print(account.balance)