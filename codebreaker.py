import random

CODE_LEN = 4
DIGITS = range(1, 9)

class Code:
    def __init__(self,code=None):
        if not code:
            self.code = self._gen_code(CODE_LEN)
        else:
            if not self.check_valid(code):
                raise ValueError("Code must be a list of integers between 1 and 8")
            self.code = code
        self.attempts = []
        self.scores = []
        self.won = False
        print(f"Code of length {CODE_LEN} generated")

    def check_valid(self, code):
        if not isinstance(code, list):
            return False
        for i in code:
            if not isinstance(i, int) or i not in DIGITS:
                return False
        return True

    def _gen_code(self,len):
        arr = []
        for i in range(len):
            arr.append(random.choice(list(DIGITS)))
        return arr

    def make_guess(self,guess):
        self.attempts.append(guess)
        if (guess.__eq__(self.code)):
            self.won = True
            return f"You guessed the code in {len(self.attempts)} guesses!"
        score = self.score_guess(guess)
        self.scores.append(score)
        return "#"*score[0] + "*"*score[1]
        

    def score_guess(self,guess):
        if not self.check_valid(guess):
            raise ValueError("Guess must be a list of integers between 1 and 8")
        if len(guess) != CODE_LEN:
            raise ValueError(f"Guess must be a list of length {CODE_LEN}")
        exact = 0
        missplaced = 0
        code_copy = self.code.copy()
        for i in range(CODE_LEN):
            if guess[i] == code_copy[i]:
                exact += 1
        for i in range(CODE_LEN):
            if guess[i] in code_copy:
                code_copy.remove(guess[i])
                missplaced += 1
        return (exact, missplaced - exact)

    def get_scored_guesses(self):
        return list(zip(self.attempts, self.scores))


def get_input(prompt, valid_inputs=None):
    user_input = input(prompt)
    if valid_inputs is not None:
        while valid_inputs(user_input) == False:
            user_input = input(f"Invalid input. {prompt}")

    return user_input

def valid_guess(guess, can_help=True):
    if (guess == "help" and can_help):
        return True
    if (len(guess) != CODE_LEN):
        return False
    for i in guess:
        if (not i.isdigit() or int(i) not in DIGITS):
            return False
    return True

def ask_ai(guesses):
    return "AI is not available yet"

def format_guess(guess):
    return [int(i) for i in guess]

# START GAME
difficulty = get_input("Codebreaker. Select difficulty (1-3): ", lambda x: x in ["1", "2", "3"])
CODE_LEN = int(difficulty) + 3
code = Code()

# RUN GAME LOOP
while True:
    guess = get_input(f"Enter your guess as a {CODE_LEN}-digit number using digits 1-8 (or type 'help' for help): ", valid_guess)
    if (guess == "help"):
        print("The code is a sequence of numbers between 1 and 8. You need to guess the correct sequence.")
        print("After each guess, you will receive feedback in the form of '#' and '*'.")
        print("'#' indicates a correct number in the correct position.")
        print("'*' indicates a correct number in the wrong position.")
        inp = input("Would you like to see the best guess determined by an AI? (y/n): ")
        if (inp == "y" or inp == "Y"):
            print(ask_ai(code.get_scored_guesses()))
        guess = get_input(f"Enter your guess as a {CODE_LEN}-digit number using digits 1-8: ", lambda x: valid_guess(x, can_help=False))
    print(code.make_guess(format_guess(guess)))
    if (code.won):
        break