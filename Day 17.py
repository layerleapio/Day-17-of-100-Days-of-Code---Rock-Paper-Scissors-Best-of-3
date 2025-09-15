

print("Let's play Rock, Paper, Scissors!")
print()
print("When it's your turn, type in one of the following moves: R, P or S")
print()
player1counter = 0
player2counter = 0

while True:
  player1 = input("Player 1, make your move: ")
  player2 = input("Player 2, make your move: ")


  print()

    
  if player1 == "R" and player2 == "R":
    print ("It's a tie!")
    print()
  elif player1 == "R" and player2 == "P":
    print("Player 2 wins!")
    print()
    player2counter += 1
  elif player1 == "R" and player2 == "S":
    print("Player 1 wins!")
    print()
    player1counter += 1
  elif player1 == "P" and player2 == "P":
    print("It's a tie!")
    print()
  elif player1 == "P" and player2 == "R":
    print("Player 1 wins!")
    print()
    player1counter += 1
  elif player1 == "P" and player2 =="S":
    print("Player 2 wins!")
    print()
    player2counter += 1
  elif player1 == "S" and player2 == "S":
    print("It's a tie!")
    print()
  elif player1 == "S" and player2 == "R":
    print("Player 2 wins!")
    print()
    player2counter += 1
  elif player1 == "S" and player2 == "P":
    print("Player 1 wins!")
    print()
    player1counter += 1
  else:
    print()
    print("Invalid answer")

  if player1counter == 3:
    print()
    print("Player 1 has reached a score of 3, therefore they have won the game!")
    break
  elif player2counter == 3:
    print()
    print("Player 2 has reached a score of 3, therefore they have won the game!")
    break

  