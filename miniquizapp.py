
# various level of  quiz 
easy_questions=[
    "1) Who is known as the Mother of Dragons?",
    "2) What is the name of Jon Snow’s direwolf?",
    "3) Who pushed Bran Stark out of the window in Season 1?"
]
easy_options=[
      ["A) cersei lannister","B )Daenery's Targaryen","C)Sansa stark","D)melisandre"],
      ["A)Ghost","B)Nymeria","C)Summer","D)shaggydog"],
      ["A)jaime lannister","B)cersei lannister","C)petyr baelish","D)sandor clegane"]
]
easy_answers=["B","A","A"]
medium_questions=[
      "4)which House’s words are Winter is coming ?",
      "5)who kills tywin lannister?",
      "6)Arya stark trained with which group of assassins?"
]
medium_options=[
       ["A)Lannister","B)stark","C)Targaryen","D)Greyjoy"],
       ["A)Tyrion lannister","B)jamie lannister","C)varys","D)Oberyn martell"],
       ["A)The sparrows","B)The faceless men","C)The brotherhood without banners","D)The goldenn company"]
]
medium_answers=["B","A","B"]
hard_questions=[
        "7)What is the ancestral sword of House Stark called?",
        "8) Who resurrects Jon snow after he is mudered by the night'swatch?",
        "9) What was the real name of Jon Snow, revealed in Season 8?",
        "10) who was responsible for poisoning king joffery at the purple wedding ?"
]
hard_options=[
          ["A)longclaw","B)Needle","C) Ice","D)oathkeeper"],
          ["A)Melisandre","B)thoros of Myr","C)The lord of light directly","D)Bran stark"],
          ["A)Aegon Targaryen","B)Rhaegar Targaryen","C)Aemon Targaryen","D)Viserys Targaryen"],
          ["A)Olenna tyrell","B)petry baelish","C)tyeion lannister","D)oberyn Martell"]
]
hard_answers=["C","A","A","A"]
def ask_question(questions,options,answers):
    score=0
    for i in range (len(questions)):
        print(questions[i])
        for opt in options[i]:
            print(opt)
        user_answers=input("enter your answer A/B/C/D:").strip().upper()
        if user_answers==answers[i]:
            print("✅ Correct!\n")
            score+=1
        else:
            print(f"❌wrong! correct answer is {answers[i]}. \n")
    return score
def Quiz():
    print("----🏆🥳👨🏼‍🏫🏆 Welome to mini Quiz App🏆🥳👨🏼‍🏫🏆----")
    print("😇  Easy level  😇")
    easy_score=ask_question(easy_questions,easy_options,easy_answers)
    print(f"Your easy level score: {easy_score}/3\n")
    if easy_score<2:
         print("❌Your did not pass eassy level.try again!")
         return
    print("🤔  Medium Level  🤔")
    medium_score=ask_question(medium_questions,medium_options,medium_answers)
    print(f"Your Medium level score: {medium_score}/3\n")
    if medium_score<2:
         print("❌Your did not pass eassy level.try again!")
         return
    print("🥵🥵  Hard Level  🥵🥵")
    hard_score=ask_question(hard_questions,hard_options,hard_answers)
    print(f"Your Medium level score: {hard_score}/4\n")
    if hard_score>=2:
         print("🎉 CONGRATULATIONS! Your completed all levels of successfully!")
    else:
        print("🚷 You reached the hard level but did not pass .Good Try!")
Quiz()
    
