import random
from typing import Iterable, List

from .art import logo, stages
from .words import word_list as DEFAULT_WORD_LIST


class HangmanGame:
    """Simple Hangman game logic for the CLI application."""

    def __init__(self, word_list: Iterable[str] = None, lives: int = 6):
        self.word_list: List[str] = list(word_list or DEFAULT_WORD_LIST)
        self.initial_lives = lives
        self.reset()

    def reset(self) -> None:
        self.chosen_word: str = random.choice(self.word_list)
        self.lives: int = self.initial_lives
        self.guessed_letters: set[str] = set()
        self.correct_letters: set[str] = set()
        self.game_over: bool = False
        self.won: bool = False

    @property
    def masked_word(self) -> str:
        return "".join(
            letter if letter in self.correct_letters else "_"
            for letter in self.chosen_word
        )

    @property
    def guessed_word(self) -> str:
        return " ".join(self.masked_word)

    def process_guess(self, guess: str) -> str:
        guess = guess.lower().strip()
        if len(guess) != 1 or not guess.isalpha():
            return "invalid"

        if guess in self.guessed_letters:
            return "duplicate"

        self.guessed_letters.add(guess)

        if guess in self.chosen_word:
            self.correct_letters.add(guess)
            if "_" not in self.masked_word:
                self.game_over = True
                self.won = True
                return "win"
            return "correct"

        self.lives -= 1
        if self.lives <= 0:
            self.game_over = True
            self.won = False
            return "lose"

        return "incorrect"

    def play(self, input_func=input, output_func=print) -> None:
        output_func(logo)
        output_func(f"Word to guess: {self.guessed_word}")

        while not self.game_over:
            output_func("\n" + "*" * 60)
            output_func(f"Lives left: {self.lives}")
            output_func(f"Guessed letters: {', '.join(sorted(self.guessed_letters)) or 'none'}")

            guess = input_func("Guess a letter: ")
            status = self.process_guess(guess)

            if status == "invalid":
                output_func("Please enter a single alphabetic character.")
                continue
            if status == "duplicate":
                output_func("You already guessed that letter.")
            elif status == "correct":
                output_func("Nice! That letter is in the word.")
            elif status == "incorrect":
                output_func(f"{guess} is not in the word. Lose a life.")
            elif status == "win":
                output_func(f"Correct! The word was {self.chosen_word}.")
                output_func("**************************** YOU WIN ****************************")
            elif status == "lose":
                output_func("No lives left.")
                output_func(f"*************************** YOU LOSE ***************************\nThe word was {self.chosen_word}.")

            output_func(f"Word to guess: {self.guessed_word}")
            output_func(stages[self.lives])
