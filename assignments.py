#A python program that prompts a user to enter
#a number and checks whether the number is
#even or odd
#A prompt for a user to enter
number = int(input("Enter a number:"))
#To check whether the number is even or odd
if number == 0 :
    print("The number is neutral.")

elif number % 2 == 0:
    print("Number is odd")
else:
    print("The number is odd.")