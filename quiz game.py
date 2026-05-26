
import random
while True:
    questions=["What is the capital of France?","Which planet is known as the Red Planet?","How many sides does a triangle have?","Who developed Python?","What does CPU stand for?"]

    question_asked = random.choice(questions)
    print(question_asked)
    answers = input("enter your answer:")
    score = 0
    
    if question_asked == "What is the capital of France?" and answers == "paris":
        print("CORRECT ANSWER")
        score += 1
        print("your get",score,"point")
       
    elif question_asked == "Which planet is known as the Red Planet?" and answers == "mars":
        print("CORRECT ANSWER  ")
        score += 1
        print("you get ",score,"point")
    elif question_asked == "How many sides does a triangle have?" and answers == "3":
        print("CORRECT ANSWER ")
        score += 1
        print("you get",score,"point")
        
    elif question_asked == "Who developed Python?" and answers == "guido van russom":
        print("CORRECT ANSWER ")
        score += 1
        print("you get",score,"point")
    elif question_asked == "What does CPU stand for?" and answers == "central processing unit":
        print("CORRECT ANSWER")
        score +=1
        print("you get ",score,"point")

    else:
        print("wrong answer man")


        
    
   

