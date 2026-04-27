def findDisappearedNumbers(nums):
    temp = 0
    res= []
    sortedList = set(nums)
    for i in range(1,len(nums)+1):
        if i not in sortedList:
            res.append(i)
    return res
nums = [1,1]
print(findDisappearedNumbers(nums))
