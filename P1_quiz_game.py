#Normal Quiz_game :-

# d = {"1": "a","2":"b"}
# print(d["1"])


quiz = {
    1: {"que":"What is capital of india ?",
    "options":["Delhi","Rajasthan","Gujarat","Maharastra"], 
    "answer":"Delhi"},

    2: {"que":"Which is national bird of india ?",
    "options":["Parrot","Peacock","Sparrow","Pigeon"], 
    "answer":"Peacock"},

    3: {"que":"Who is PM of india ?",
    "options":["Rajnath singh","Pratibha patil","Narendra modi","Amit shah"], 
    "answer":"Narendra modi"},

    4: {"que":"In the following who is footballer of india ?",
    "options":["Mbappe","Lionel messi ","Suarez","Sunil chetri"], 
    "answer":"Sunil chetri"},

    5: {"que":"Which is the largest state in terms of area in india ?",
    "options":["Delhi","Rajasthan","Gujarat","Maharastra"], 
    "answer":"Rajasthan"},
}

# print(quiz[1])
# print(quiz[1]["que"])

score=0
srno = 0
for k,v in quiz.items():
    srno+=1
    question =quiz[k]['que']
    print(f"Question:{srno} {question}")

    for i in quiz[k]['options']:
        options = i
        print(options)

    given_answer = str(input("Enter Your Answer: "))
    answer = quiz[k]['answer']

    if given_answer.capitalize() == answer:
        print("Your Answer Is Correct ✅ : ",answer)
        score+=1
        print("Current Score: ",score)
    else:
        print("Your Answer Is Incorrect ❌ , Correct Answer Is : ",answer)   
        print("Current Score: ",score) 


print(f"You have Scored {score} out of {len(quiz)}")
                


