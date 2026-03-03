# 1 topshiriq
class Person:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance

    def show_balance(self):
        return self.__balance
p=Person("Qodirali",100000)
print(p.name)          
print(p.show_balance())
# 2 topshiriq
class Person:
    def __init__(self,name,surename,age,phone_number,balance,passport):
        self.name=name
        self.surename=surename
        self._age=age
        self._phone_number=phone_number
        self.__balance=balance
        self.__passport=passport
    
    def show_balance(self,password):
        if password=="1254":
            return f"Assalomu Alaykum Qodirali,\nSizning balansingiz: {self.__balance}"
        else:
            return f"Uzr passwordni xato kiritdingiz!"
    
    def change_balance(self,password,amount):
        if password=="1254":
            if amount>=self.__balance:
                return f"Kartadan bunday summa mavjud emas"
            else:
                self.__balance=self.__balance-amount
                return f"{amount} so'm pul muvaffaqiyatli yechildi! \nKartangizdagi qoldiq {self.__balance} so'm"
        else:
            return f"Uzr passwordni xato kiritdingiz!"

qodirali=Person("Qodirali","Toshkenlu",15,"+998994345689",1000000,"AA12345678")
print(qodirali.name)
print(qodirali.surename)
print(qodirali._age)
print(qodirali._phone_number)
parol=input("Qodirali parolni kirit: ")
print(qodirali.show_balance(parol))
print(qodirali.change_balance("1254",500000))
# 3 topshiriq
class Ota:
    def __init__(self, ism, yosh):
        self.ism=ism
        self._yosh=yosh

class Bola(Ota):
    def malumot(self):
        print(f"Ism: {self.ism}")
        print(f"Yosh: {self._yosh}")

obj=Bola("Qodirali",24)
obj.malumot()
# 4 topshiriq
# -
# 5 topshiriq
class BankAccount:
    def __init__(self, owner, balance):
        self.owner=owner
        self.__balance=balance 

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        self.__balance+=amount

    def withdraw(self, amount):
        if amount<=self.__balance:
            self.__balance-=amount
        else:
            print("Yetarli mablag‘ yo‘q!")

obj=BankAccount("Qodirali",1000000)
print("Balans:",obj.get_balance())
obj.deposit(50000)
obj.withdraw(200000)
print("Oxirgi balans:",obj.get_balance())
