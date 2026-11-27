nums = [1,2,3,4,5,6,7,8,9]
start_index=int(input())
final_index=int(input())
result=0
for i in range(start_index,final_index+1):
    result += nums[i]
print(result)
