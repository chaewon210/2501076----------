# 32
a = list(map(int,input("본인이 좋아하는 숫자 10개: ").split()))
b = set(a[:5])
c = set(a[5:])
d = set.union(b,c)
e = set.intersection(b,c)
print(d,e)

# 33
a = list(map(int,input("본인이 좋아하는 숫자 10개: ").split()))
b = set(a[:5])
c = set(a[5:])
d = set.difference(b,c)
e = set.symmetric_difference(b,c)
print(d,e)

# 34
a = set(map(int,input("본인이 좋아하는 숫자 5개: ").split()))
a.update([100])
print(a)

# 35
a = {100,200,300,400,500}
b = {400,500,600,700,800}
a &=b
a -=b
a ^=b
print(a)

# 36
a = {100, 200, 300, 400, 500}
b = {100, 200, 300, 400, 500}
if a==b:
    print("동시")
elif a >= b:
    print("상위")
elif a <= b:
    print("부분")
else:
    print("속하는 관계 아님")

# 37
a = set(map(int,input("본인이 좋아하는 숫자 5개: ").split()))
a.add(1000)
b = list(a)
b.pop()
print(set(b))

# 38
multiples = {x for x in range(1,101) if x % 3 ==0 and x % 5 ==0 }
print(multiples)