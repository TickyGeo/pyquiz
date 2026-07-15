from question import Question

question_prompts = [
    "Which city is the capital of Russia?\n(a) Moscow\n(b) Saint Petersburg\n(c) Rostov on Don\n\n",
    "From which country Natakhtari Lemonade is?\n(a) Spain\n(b) USA\n(c) Georgia\n\n",
    "From which country Minecraft is?\n(a) South Korea\n(b) Japan\n(c) Sweden\n\n",
]

questions = [
    Question(question_prompts[0], "a"),
    Question(question_prompts[1], "c"),
    Question(question_prompts[2], "c"),
]

def run_test(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print(f"You got {str(score)} / {str(len(questions))} correct")

run_test(questions)