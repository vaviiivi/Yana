h=int(input())
m=int(input())
x=int(input())
y=int(input())
sum=x+y
min=0
while True:
    y+=1
    min+=1
    if y==m:
        y=0
        x+=1
    if x+y == sum:
        break
print(min)