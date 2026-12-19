from datetime import datetime
name = 'pratik'
age= 33
print(name.upper())
class dog:
    def __init__(self, name, breed,owner):
        self.name = name
        self.breed = breed
        self.owner = owner

    def bark(self):
        print("woof")
class owner:
    def __init__(self,name,address,contact_number):
        self.name = name 
        self.address = address
        self.contact_number = contact_number
owner1=owner('pratik','india','123456789')
dog1 = dog('tuffy','pug',owner1)
dog1.bark()
print(dog1.owner.name)
print(dog1.name)
print(dog1.breed)
owner2=owner('sid','china','123456789')
dog2 = dog('sunny','pomerian',owner2)
dog2.bark()
print(dog2.owner.name)
print(dog2.name)
print(dog2.breed)
class person:
    def __init__(self,name,age):
        self.name = name 
        self.age = age
    def greet(self):
        print(f"hello my name is {self.name} and i am {self.age} years old")
person1 = person('pratik',33)        
person1.greet()
person2 = person('sid',32)
person2.greet()
person3 = person('zac',40)
person3.greet()



class User:
    def __init__(self,name,age,email):
        self.name = name 
        self.age = age
        self.email = email
    
    
    def say_hi(self,user):
        print(f"sending message from {self.name} to {user.name}: hii {user.name}")
    def cleanemail(self):
        return self.email.lower().strip()
    def get_email(self):
        return self.email 
   
    def set_email(self,new_email):
        self.email = new_email
user4 = User('pratik',33,'abcxyz@gmail.com')
print(f"email accessed at {datetime.now()}") 
print(user4.get_email())
     
user3 = User('batman',33,' Dxyz@gmail.com ')
print(user3.cleanemail())
user1 = User('pratik',33,'xyz@gmail.com')

user2 = User('sid',32,'xz@gmail.com')
user1.say_hi(user2)
user2.say_hi(user1) 


user1.name = 'amish'
print(user1.name)

class User:
    user_count = 0
    def __init__(self,name,age):
        self.age = age 
        User.user_count += 1
    #def display_user(self):
        #print(f"my name is :{self.name} and my age is: {self.age}")
user1 = User('pratik', '33')
user2 = User('sid', '44')
print(User.user_count)
#print(user1.user_count)
#print(user2.user_count)

class BankAccount:
    bankbalance = 200
    def __init__(self,owner,balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self,amount):
        if amount > 0:
            self.balance += amount
            print(f"{self.owner} new balance is {self.balance}")
        else:
            print("deposit must be in positive")
    @staticmethod
    def interest_rate(rate):
            return 0<=rate<=5
account = BankAccount('pratik',100)

account.deposit(500)
print(BankAccount.interest_rate(3))
print(BankAccount.interest_rate(100))

class badaccount:
    def __init__(self,balance):
        self.balance = balance 
account=badaccount(0.0)
account.balance = -1
print(account.balance)        
        
class goodaccount:
    def __init__(self):
        self._balance = 0.0
    @property
    def balance(self):
        return self._balance 
        
    def deposit(self,amount):
        if amount <= 0:
            raise ValueError("deposit postive")
        else:
            self._balance += amount 
    def withdraw(self , amount):
        if amount <= 0:
            raise ValueError("amount should be positive")
        if amount >= self._balance:
            raise ValueError("insufficient funds ")
        self._balance -= amount
account = goodaccount()    
account._balance = 1
print(account._balance)
account.deposit(1.99)
print(account._balance)
account.withdraw(1.99)
print(account._balance)

class car1:
    def __init__(self,model,year,price):
        self.model = model 
        self.year = year
        self.price = price 
    def start(self):
        print("car is starting")
    def stop(self):
        print("car stops")    
class car2(car1):
    def __init__(self,model,year,price,brand):
        super().__init__(model,year,price)
        self.brand = brand
class bike(car1):
    def __init__(self,model,year,price,num_wheels):
        super().__init__(model,year,price)
        self.num_wheels = num_wheels
cars = car2('swift',2012,4,'marutisuz')        
bikes = bike('avenger',2018,3,2)

print(cars.model)
print(bikes.model)
print(cars.__dict__)
print(bikes.__dict__)
print(cars.start)
print(cars.stop)
cars.start()
cars.stop()
print(cars.start())


class car:
    def __init__(self,model,year):
        self.model = model 
        self.year = year

    def start(self):
        print("car starts")
    def stop(self):
        print("cars stops")
class motor:
    def __init__(self,brand,model):
        self.brand = brand 
        self.model = model 
    def start(self):
        print('moto start')
    def stop(self):
        print('moto stops') 
vehicles = [car('swift', 2012 ),motor('harley',2015)]
for values in vehicles:
    if isinstance(values,car):
        print(f"inspecting {values.model} {values.year} ({type(values).__name__})")
        values.start()
        values.stop()
    elif isinstance(values,motor):
        print(f"inspct {values.brand} {values.model} ({type(values).__name__})")
        values.start()
        values.stop()
    else:
        raise Exception("error")


class student:
    def __init__(self,name,age,course):
        self.name = name 
        self.age = age 
        self.course = course 
    def biology(self):
        print(f"my name is {self.name} and my course is {self.course}")
class student1:
    def __init__(self,name,age,course):
        self.name = name 
        self.age = age 
        self.course = course 
    def cs(self):
        print(f"my name is {self.name} and my course is {self.course}")
listname:list[student|student1] = [student('pratik',24,'cs'),student1('sid',22,'it')]
for department in listname:
   if isinstance (department,student):
       department.biology()
   elif isinstance(department,student1):
        department.cs() 

