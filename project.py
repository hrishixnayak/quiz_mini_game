print("Welcome to my computer Quiz")
playing = input("Do you want to play?" )
if playing.lower() != "yes":
    quit()
print("lets play")
score = 0
answer = input("What does CPU stand for? ")
if answer.lower() == "central processing unit":
    print("correct!")
    score +=1
else:
    print("you are a dumb")
question2 = input("What is subset of AI ?")
if question2.lower() ==  "machine learning":
    print("you are fucking genius ")
    score +=1
else:
    print("dumb dumb dumb")
question3 = input("woher kommst du?")
if question3.lower() == "deutschland":
    print("absolutely correct")
    score +=1
else:
    print("dumb dumb dumb !!!!")
print("you got", str(score), "questions correct")
    