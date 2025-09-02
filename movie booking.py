def SingleTon(arg):
    l=[]
    def inner():
        if len(l)==0:
            obj=arg()
            l.append(obj)
        return l[0]
    return inner
@SingleTon
class movie1():
    def __init__(self):
        self.seats=200
    def booking(self):
        print(f'available seats:{self.seats}')
        tickets=int(input('enter the no of seats:'))
        if 0<tickets<=self.seats:
            self.seats-=tickets
            print("tickets booked succesfully")
        else:
            print("invalid seats")

@SingleTon
class movie2():
    def __init__(self):
        self.seats=250
    def booking(self):
        print(f'available seats:{self.seats}')
        tickets=int(input('enter the no of seats:'))
        if 0<tickets<=self.seats:
            self.seats-=tickets
            print("tickets booked succesfully")
        else:
            print("invalid seats")

@SingleTon
class movie3():
    def __init__(self):
        self.seats=300
    def booking(self):
        print(f'available seats:{self.seats}')
        tickets=int(input('enter the no of seats:'))
        if 0<tickets<=self.seats:
            self.seats-=tickets
            print("tickets booked succesfully")
        else:
            print("invalid seats")
        
def Bmys():
    print('1)movie1 \n2)movie2 \n3)movie3')
    select=int(input('enter the movie to watch:'))
    if select==1:
        user=movie1()
        user.booking()
    elif select==2:
        user=movie2()
        user.booking()
    elif select==3:
        user=movie3()
        user.booking()
    else:
        print("invalid movie")
cust1=Bmys()
print("-----------------")
cust2=Bmys()
print("-----------------")
cust3=Bmys()
        
    
    
