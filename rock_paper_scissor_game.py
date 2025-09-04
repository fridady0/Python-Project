import random

def get_choice():
    player_choice = input("Enter a choice (rock, paper, scissors ): ")
    options = ["rock" , "paper" , "scissors"]
    computer_choice = random.choice(options)  # random.choice() where random is module and choice(for single return) and choices(for multiple return values) are 2 different functions. 
    choices = {"player" : player_choice , "computer" : computer_choice}
    return choices

def check_win(player , computer):
    print(f"Player Choose : {player} , Computer choose : {computer}")
    if(player == computer):
        return "Its a draw"
    
    elif player == "rock" :
      if computer == "scissors":
        return "Rock smashes scissors ! You Win! "
      else:
        return "Paper covers rock ! You Lost! "
        
    elif player == "paper" :
      if computer == "rock":
        return "Paper covers rock! You Win! "
      else:
        return "Scissors cut paper ! You Lost!"
      
    elif player == "scissors" :
      if computer == "paper":
        return "Scissor cuts paper ! You Win! "
      else:
        return "Rock smashes scissors ! You Lost!"    
    

choices = get_choice()
result = check_win(choices["player"] , choices["computer"])
print(result)