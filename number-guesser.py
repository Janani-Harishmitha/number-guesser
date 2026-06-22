import random
number=random.randint(1,100)
while True:
    guess=int(input('guess the number btwn 1 and 100:'))
    if guess < number:
        print( 'try greater')
    elif guess > number:
        print('try lesser')
    else:
        print('congrats,winner.The ans is ',number)
        break
