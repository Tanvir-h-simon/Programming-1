# nums_in_words = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
#          6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
#
# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# nums.sort(key=lambda num: nums_in_words[num])
# print(nums)

nums = [1, 10, 111, 19, 2]
nums.sort(key=str)
print(nums)