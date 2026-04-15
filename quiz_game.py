name = input("Enter your name:- ")

print("----Python Quiz Game---- ")
print("Welcome ", name )
print("How many questions do you want ? ")
print("Option 1:- 5 Questions")
print("Option 2:- 10 Questions")
print("Option 3:- 15 Questions")

option_input = input("Enter Option:- Like(1, 2 or 3) ")

if int(option_input) == 1:
    score1 = 0
    print("Q1/5: What keywords is used to define a function in python ?")
    print("a) func")
    print("b) def")
    print("c) define")
    print("d) function")
    ans1 = "b"
    answer1 = input("Enter your option:- ")
    if answer1 == ans1:
        print("Correct Answer. Well Done")
        score1 +=1
    else:
        print("Unfortunately, its wrong. The correct answer is :- ", ans1)
    
    print("Q2/5: What is the output of type (3.14) ?")
    print("a) int")
    print("b) double")
    print("c) float")
    print("d) number")
    ans2 = "c"
    answer2 = input("Enter your option:- ")
    if answer2 == ans2:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans2)

    print("Q3/5: Which of these is a valid dictionary in python ?")
    print("a) [1,2,3]")
    print("b) (1,2,3)")
    print("c) {1,2,3}")
    print("d) key: value")
    ans3 = "d"
    answer3 = input("Enter your option:- ")
    if answer3 == ans3:
        print("Correct answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is :- ", ans3)
    
    print("Q4/5: What does len('hello') return ?")
    print("a) 4")
    print("b) 6")
    print("c) 5")
    print("d) None")
    ans4 = "c"
    answer4 = input("Enter your option:- ")
    if answer4 == ans4:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans4)

    print("Q5/5: Which loop is used when number of iterations is unknown ?")
    print("a) for loop")
    print("b) while loop")
    print("c) do-while")
    print("d) repeat loop")
    ans5 = "b"
    answer5 = input("Enter your option:- ")
    if answer5 == ans5:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans5)
    
    print("Score is:- ", score1)

elif int(option_input) == 2:
    score1 = 0

    print("Q1/10: What keywords is used to define a function in python ?")
    print("a) func")
    print("b) def")
    print("c) define")
    print("d) function")
    ans1 = "b"
    answer1 = input("Enter your option:- ")
    if answer1 == ans1:
        print("Correct Answer. Well Done")
        score1 +=1
    else:
        print("Unfortunately, its wrong. The correct answer is :- ", ans1)
    
    print("Q2/10: What is the output of type (3.14) ?")
    print("a) int")
    print("b) double")
    print("c) float")
    print("d) number")
    ans2 = "c"
    answer2 = input("Enter your option:- ")
    if answer2 == ans2:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans2)

    print("Q3/10: Which of these is a valid dictionary in python ?")
    print("a) [1,2,3]")
    print("b) (1,2,3)")
    print("c) {1,2,3}")
    print("d) key: value")
    ans3 = "d"
    answer3 = input("Enter your option:- ")
    if answer3 == ans3:
        print("Correct answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is :- ", ans3)
    
    print("Q4/10: What does len('hello') return ?")
    print("a) 4")
    print("b) 6")
    print("c) 5")
    print("d) None")
    ans4 = "c"
    answer4 = input("Enter your option:- ")
    if answer4 == ans4:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans4)

    print("Q5/10: Which loop is used when number of iterations is unknown ?")
    print("a) for loop")
    print("b) while loop")
    print("c) do-while")
    print("d) repeat loop")
    ans5 = "b"
    answer5 = input("Enter your option:- ")
    if answer5 == ans5:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans5)
    
    print("Q6/10: Which is the correct way to open a file in Python?")
    print("a) open(file, mode)")
    print("b) file.open()")
    print("c) openfile()")
    print("d) fopen()")
    ans6 = "a"
    answer6 = input("Enter your option:- ")
    if answer6 == ans6:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans6)

    print("Q7/10: Which data type is immutable?")
    print("a) list")
    print("b) dictionary")
    print("c) tuple")
    print("d) set")
    ans7 = "c"
    answer7 = input("Enter your option:- ")
    if answer7 == ans7:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans7)

    print("Q8/10: What is used to handle exceptions?")
    print("a) try-except")
    print("b) if-else")
    print("c) for loop")
    print("d) def")
    ans8 = "a"
    answer8 = input("Enter your option:- ")
    if answer8 == ans8:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans8)

    print("Q9/10: Which operator is used for exponent?")
    print("a) ^")
    print("b) **")
    print("c) //")
    print("d) %")
    ans9 = "b"
    answer9 = input("Enter your option:- ")
    if answer9 == ans9:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans9)

    print("Q10/10: Which keyword is used to create a class?")
    print("a) function")
    print("b) class")
    print("c) def")
    print("d) object")
    ans10 = "b"
    answer10 = input("Enter your option:- ")
    if answer10 == ans10:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans10)

    print("Score is:- ", score1)

elif int(option_input) == 3:
    score1 = 0

    print("Q1/15: What keywords is used to define a function in python ?")
    print("a) func")
    print("b) def")
    print("c) define")
    print("d) function")
    ans1 = "b"
    answer1 = input("Enter your option:- ")
    if answer1 == ans1:
        print("Correct Answer.")
        score1 +=1
    else:
        print("Unfortunately, its wrong. The correct answer is :- ", ans1)

    print("Q2/15: What is the output of type (3.14) ?")
    print("a) int")
    print("b) double")
    print("c) float")
    print("d) number")
    ans2 = "c"
    answer2 = input("Enter your option:- ")
    if answer2 == ans2:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans2)

    print("Q3/15: Which of these is a valid dictionary in python ?")
    print("a) [1,2,3]")
    print("b) (1,2,3)")
    print("c) {1,2,3}")
    print("d) key: value")
    ans3 = "d"
    answer3 = input("Enter your option:- ")
    if answer3 == ans3:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is :- ", ans3)

    print("Q4/15: What does len('hello') return ?")
    print("a) 4")
    print("b) 6")
    print("c) 5")
    print("d) None")
    ans4 = "c"
    answer4 = input("Enter your option:- ")
    if answer4 == ans4:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans4)

    print("Q5/15: Which loop is used when number of iterations is unknown ?")
    print("a) for loop")
    print("b) while loop")
    print("c) do-while")
    print("d) repeat loop")
    ans5 = "b"
    answer5 = input("Enter your option:- ")
    if answer5 == ans5:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans5)

    print("Q6/15: Which is the correct way to open a file in Python?")
    print("a) open(file, mode)")
    print("b) file.open()")
    print("c) openfile()")
    print("d) fopen()")
    ans6 = "a"
    answer6 = input("Enter your option:- ")
    if answer6 == ans6:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans6)

    print("Q7/15: Which data type is immutable?")
    print("a) list")
    print("b) dictionary")
    print("c) tuple")
    print("d) set")
    ans7 = "c"
    answer7 = input("Enter your option:- ")
    if answer7 == ans7:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans7)

    print("Q8/15: What is used to handle exceptions?")
    print("a) try-except")
    print("b) if-else")
    print("c) for loop")
    print("d) def")
    ans8 = "a"
    answer8 = input("Enter your option:- ")
    if answer8 == ans8:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans8)

    print("Q9/15: Which operator is used for exponent?")
    print("a) ^")
    print("b) **")
    print("c) //")
    print("d) %")
    ans9 = "b"
    answer9 = input("Enter your option:- ")
    if answer9 == ans9:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans9)

    print("Q10/15: Which keyword is used to create a class?")
    print("a) function")
    print("b) class")
    print("c) def")
    print("d) object")
    ans10 = "b"
    answer10 = input("Enter your option:- ")
    if answer10 == ans10:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans10)

    print("Q11/15: What is the output of 5 // 2?")
    print("a) 2.5")
    print("b) 3")
    print("c) 2")
    print("d) 2.0")
    ans11 = "c"
    answer11 = input("Enter your option:- ")
    if answer11 == ans11:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans11)

    print("Q12/15: Which function is used to get user input?")
    print("a) get()")
    print("b) input()")
    print("c) scan()")
    print("d) read()")
    ans12 = "b"
    answer12 = input("Enter your option:- ")
    if answer12 == ans12:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans12)

    print("Q13/15: What does 'break' do?")
    print("a) skips iteration")
    print("b) exits loop")
    print("c) pauses loop")
    print("d) restarts loop")
    ans13 = "b"
    answer13 = input("Enter your option:- ")
    if answer13 == ans13:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans13)

    print("Q14/15: What does 'continue' do?")
    print("a) stops program")
    print("b) skips current iteration")
    print("c) exits loop")
    print("d) none")
    ans14 = "b"
    answer14 = input("Enter your option:- ")
    if answer14 == ans14:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans14)

    print("Q15/15: Which symbol is used for comments in Python?")
    print("a) //")
    print("b) <!-- -->")
    print("c) #")
    print("d) **")
    ans15 = "c"
    answer15 = input("Enter your option:- ")
    if answer15 == ans15:
        print("Correct Answer.")
        score1 += 1
    else:
        print("Unfortunately, its wrong. The correct answer is ", ans15)

    print("Score is:- ", score1)

else:
    print("Invalid option")