questions=[{"question":"what is 5x2=?","answer":"10"},
           {"question":"what is the national bird of india","answer":"peacock"},
           {"question":"2+2=?","answer":"4"}]

def play():
    score=0

    for q in questions:
        user_ans=input(q["question"] + " ")

        if user_ans.lower()==q["answer"]:
            print("Correct")
            score+=1
        else:
            print("Wrong")
            print("\nCorrect ans is, ",q["answer"])

        print("\n Your score is :",score)
        percentage=(score/len(questions))*100
        print("your percentage is ",percentage)


while True:
     
     play()
     choice=input("do you want to play again(Y/N)?: ")

     if choice=="N"or"n"or"no"or"NO":
         print("thanks")
         break
        
    
