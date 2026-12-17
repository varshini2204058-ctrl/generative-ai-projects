a=int(input("a:"))
b=int(input("b:"))
c=int(input("c:"))
print(f"Before swap\n a:{a}\t b:{b}\t c:{c}")
d=a
a=c
c=b
b=d
print(f"after swap\n a:{a}\t b:{b}\t c:{c}")