import random
def check(comp,user):
    if comp == user:
        return 0
    if comp == 0 and user == 1:
        return -1
    if comp == 2 and user == 0:
        return -1
    else:
        return 1
comp = random.randint(0,2)
user = int(input("Enter 0 for snake,1 for water and 2 for Gun: "))
score = check(comp,user)
print("You",user)
print("Computer",comp)
if score == 0:
    print("Draw")
elif score == -1:
    print("You lose!")
else:
    print("You won!!!")
    

    














# import random 
# n = random.randint(1,3)
# inp = int(input("Enetr your number"))
# if inp == n:
    # print("Draw!")
# elif inp == 3 and n==1:
    # print("Computer Wins")
# elif inp == 1 and n==3:
    # print("You Won")
# 
