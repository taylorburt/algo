
def missing(nums):
    print(nums)
    if max(nums) == len(nums)+1:
        print(max(nums) + 1)
    else:
        print("x")

missing([3,0,1])
missing([0,1])