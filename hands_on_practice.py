import random 
#guesing game.- using i-else statement.
numbers = [0,1,2,3,4,5,6,7,8,9]
guessNum = random.choice(numbers)
# print(guessNum) -->Used to check the win case test.
print("!!THE GAME BEGINS!!")
print("The Game Of Guessing.!!")
print("RULES: \n 1.Only 5 tries. \n 2.numbers between 0 to 9.")
i=1
while i!=6:
  userGuess = int(input(f"Guess {i}: "))  # --> during win case test. i got to know that user entered an string not a integer. so i used int()
  if userGuess == guessNum:
    print("CONGRATS!!.. You have guessed right..!!")
    break
  else:
    if i==5:
      print("SORRY MATE GAMES ENDS HERE> BETTER LUCK NXT TIME...")
      break
    else:
      print("NAAHH NAAHH GUESS AGAIN.. ")
      i+=1
