nums=[1,2,3,4,5,6,7,8,9]
max_i=0
for i in range (len(nums)):
    if nums[i]>nums[max_i]:
        max_i=i
nums[0],nums[max_i]=nums[max_i],nums[0]
print(nums)