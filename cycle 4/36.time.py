class time:
    def __init__(self,hour,minute,second):
        self.hour=hour
        self.minute=minute
        self.second=second
    def __add__(self,other):
        h=self.hour+other.hour 
        m=self.minute+self.minute
        s=self.second+self.second
        m=m+s//60
        s=s%60
        h=h+m//60
        m=m%60
        return time(h,m,s)
print("time 1")
h1=int(input("enter hour: "))
m1=int(input("enter minute: "))
s1=int(input("enter second: "))
t1=time(h1,m1,s1)
print("time 2")
h2=int(input("enter hour: "))
m2=int(input("enter minute: "))
s2=int(input("enter second: "))
t2=time(h2,m2,s2)
t3=t1+t2
print("\n total time: ",t3.hour,":",t3.minute,":",t3.second)
