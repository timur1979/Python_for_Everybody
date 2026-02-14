stuff = dict()
print(stuff.get('candy',-1))

x = { 'chuck' : 1 , 'fred' : 42, 'jan': 100}
y = x.items()
print(x) 

data=list()
for i in range(1, 6):
    data.append(i)
print(data)
data.sort(reverse=True)
print(data)

days = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
print(days[2])


c = {'a':10, 'b':1, 'c':22}
for k, v in c.items() :
    print(k)
    print(v)
    print("========")
