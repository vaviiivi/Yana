n=int(input())
d1=int(input())
s1=int(input())
p1=int(input())
d2=int(input())
s2=int(input())
p2=int(input())
flight1=[d1,s1,p1]
flight2=[d2,s2,p2]
flight=[flight1,flight2]
day=-1
mins=10000000000
v=0
for i in range(len(flight)):
    if flight[i][1]>=n:
        if flight[i][0]> day or (flight[i][0]== day and flight[i][2]<mins):
            day = flight[i][0]
            mins = flight[i][2]
            v=i+1
print(mins*n,v)




