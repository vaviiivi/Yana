
a=[5,2]
c=[7,7]
s=0
if a[0]<c[0]:
    while a[0]!=c[0]:
        a[0]+=1
        s+=1
elif a[0]>c[0]:
    while a[0]!=c[0]:
        a[0]-=1
        s+=1

if a[1]>c[1]:
    while a[1]!=c[1]:
        a[1]-=1
        s+=1
elif a[1]<c[1]:
    while a[1]!=c[1]:
        a[1]+=1
        s+=1
print(s)
