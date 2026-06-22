# # def palindrome(number):
# #     number = str(number)
# #     reverse = ""

# #     for i in range(len(number)-1, -1, -1):
# #         reverse = reverse + number[i]

# #     if reverse == number:
# #         print(f"{number} is Palindrome!")
# #     else:
# #         print(f"{number} is not palindrome!")

# # number = int(input("Enter Number: "))
# # palindrome(number)

# def palindrome(number):
#     original = number
#     reverse = 0

#     while number > 0:
#         digit = number % 10
#         reverse = reverse * 10 + digit
#         number = number // 10

#     if reverse == original:
#         print(f"{original} is Palindrome")
#     else:
#         print(f"{original} is not Palindrome")
        
# number = int(input())
# palindrome(number)