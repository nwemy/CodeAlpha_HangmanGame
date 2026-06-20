import random

words = ['goat', 'elephant', 'lion', 'sheep', 'cow']

rand = random.choice(words)
display = ['_'] * len(rand)
print(display)

wrong = 0
timer = 6

while True:
    guess = str(input('Type a random alphabet: '))

    i = 0
    
    while i < len(rand):
        if rand[i] == guess:
            display[i] = guess
            
        i += 1
    print(display)
    if guess not in rand:
            wrong += 1
            timer -= 1
            print('You have ', timer, 'attempt.')

    if '_' not in display:
         print('You win!')
         break
    
    if wrong == 6:
         print('You lose!')
         break
    



        

