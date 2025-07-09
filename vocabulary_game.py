#!/usr/bin/env python3
"""
Vocabulary Practice Game for High School Students
Features:
- Multiple choice vocabulary questions
- Tracks words that students get wrong for additional practice
- Provides word roots and usage examples
- Saves progress between sessions
"""

import json
import os
import random
import time
from datetime import datetime

class VocabularyGame:
    def __init__(self):
        self.words_data = []
        self.missed_words = []
        self.user_stats = {
            "total_attempts": 0,
            "correct_answers": 0,
            "last_session": None
        }
        self.data_file = "vocabulary_data.json"
        self.stats_file = "vocabulary_stats.json"
        self.load_data()
        self.load_stats()

    def load_data(self):
        """Load vocabulary data from file or use default data if file doesn't exist"""
        try:
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                self.words_data = data.get("words", [])
                self.missed_words = data.get("missed_words", [])
        except FileNotFoundError:
            # Default vocabulary data
            self.words_data = [
                {
                    "word": "ubiquitous",
                    "definition": "present, appearing, or found everywhere",
                    "root": "Latin 'ubique' meaning 'everywhere'",
                    "usage": "Cell phones have become ubiquitous in modern society.",
                    "options": ["rare", "present everywhere", "beautiful", "dangerous"]
                },
                {
                    "word": "ephemeral",
                    "definition": "lasting for a very short time",
                    "root": "Greek 'ephemeros' meaning 'lasting only a day'",
                    "usage": "The beauty of cherry blossoms is ephemeral, lasting only a few days.",
                    "options": ["lasting for a short time", "permanent", "ugly", "meaningful"]
                },
                {
                    "word": "pragmatic",
                    "definition": "dealing with things sensibly and realistically",
                    "root": "Greek 'pragma' meaning 'deed'",
                    "usage": "We need a pragmatic approach to solve this problem.",
                    "options": ["idealistic", "practical", "emotional", "theoretical"]
                },
                {
                    "word": "ambivalent",
                    "definition": "having mixed feelings or contradictory ideas",
                    "root": "Latin 'ambi' meaning 'both' and 'valere' meaning 'to be strong'",
                    "usage": "She felt ambivalent about moving to a new city.",
                    "options": ["certain", "having mixed feelings", "angry", "happy"]
                },
                {
                    "word": "eloquent",
                    "definition": "fluent or persuasive in speaking or writing",
                    "root": "Latin 'eloqui' meaning 'to speak out'",
                    "usage": "His eloquent speech moved the entire audience.",
                    "options": ["silent", "well-spoken", "boring", "confusing"]
                },
                {
                    "word": "meticulous",
                    "definition": "showing great attention to detail; very careful and precise",
                    "root": "Latin 'meticulosus' meaning 'fearful'",
                    "usage": "The scientist was meticulous in recording her observations.",
                    "options": ["careless", "detailed", "quick", "lazy"]
                },
                {
                    "word": "benevolent",
                    "definition": "well-meaning and kindly",
                    "root": "Latin 'bene' meaning 'well' and 'volent' meaning 'wishing'",
                    "usage": "The benevolent donor gave millions to charity.",
                    "options": ["kind", "cruel", "indifferent", "selfish"]
                },
                {
                    "word": "juxtapose",
                    "definition": "place or deal with close together for contrasting effect",
                    "root": "French 'juxtaposer' from Latin 'juxta' meaning 'next to'",
                    "usage": "The author juxtaposed the character's past and present lives.",
                    "options": ["separate", "place side by side", "destroy", "create"]
                },
                {
                    "word": "verbose",
                    "definition": "using or containing more words than needed",
                    "root": "Latin 'verbosus' from 'verbum' meaning 'word'",
                    "usage": "The verbose report could have been summarized in a few paragraphs.",
                    "options": ["concise", "wordy", "clear", "brief"]
                },
                {
                    "word": "tenacious",
                    "definition": "tending to keep a firm hold of something; persistent",
                    "root": "Latin 'tenax' from 'tenere' meaning 'to hold'",
                    "usage": "Her tenacious pursuit of justice finally paid off.",
                    "options": ["giving up easily", "persistent", "weak", "careless"]
                }
            ]
            self.save_data()

    def save_data(self):
        """Save vocabulary data to file"""
        with open(self.data_file, 'w') as f:
            json.dump({"words": self.words_data, "missed_words": self.missed_words}, f, indent=2)

    def load_stats(self):
        """Load user statistics from file"""
        try:
            with open(self.stats_file, 'r') as f:
                self.user_stats = json.load(f)
        except FileNotFoundError:
            # Default stats
            pass

    def save_stats(self):
        """Save user statistics to file"""
        self.user_stats["last_session"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(self.stats_file, 'w') as f:
            json.dump(self.user_stats, f, indent=2)

    def add_word(self, word, definition, root, usage, options):
        """Add a new word to the vocabulary list"""
        new_word = {
            "word": word,
            "definition": definition,
            "root": root,
            "usage": usage,
            "options": options
        }
        self.words_data.append(new_word)
        self.save_data()
        print(f"Added '{word}' to vocabulary list.")

    def clear_screen(self):
        """Clear the terminal screen"""
        os.system('cls' if os.name == 'nt' else 'clear')

    def display_word_info(self, word_data):
        """Display detailed information about a word"""
        print("\n" + "=" * 50)
        print(f"WORD: {word_data['word'].upper()}")
        print(f"DEFINITION: {word_data['definition']}")
        print(f"ROOT: {word_data['root']}")
        print(f"USAGE: {word_data['usage']}")
        print("=" * 50 + "\n")

    def practice_session(self, use_missed_words=False):
        """Run a practice session with vocabulary words"""
        if use_missed_words and not self.missed_words:
            print("You don't have any missed words to practice yet.")
            return

        word_list = self.missed_words if use_missed_words else self.words_data
        if not word_list:
            print("No vocabulary words available. Please add some words first.")
            return

        # Shuffle the words for random order
        random.shuffle(word_list)
        
        correct_count = 0
        total_count = min(len(word_list), 10)  # Limit to 10 words per session
        
        for i, word_data in enumerate(word_list[:total_count]):
            self.clear_screen()
            print(f"Question {i+1} of {total_count}")
            print(f"\nWhat is the definition of '{word_data['word']}'?\n")
            
            # Get options and find the correct one
            original_options = word_data['options'].copy()
            
            # For each word, one of the options should exactly match the correct answer
            # For example, for "ubiquitous" the correct option is "present everywhere"
            correct_option = None
            for option in original_options:
                if option.lower() in word_data['definition'].lower() or word_data['definition'].lower() in option.lower():
                    correct_option = option
                    break
            
            # If we couldn't find a match, just use the second option as correct (based on our data structure)
            if correct_option is None:
                correct_option = original_options[1]
            
            # Randomize the order of options
            shuffled_options = original_options.copy()
            random.shuffle(shuffled_options)
            
            # Find the new index of the correct answer after shuffling
            correct_index = shuffled_options.index(correct_option)
            
            # Display options
            for j, option in enumerate(shuffled_options):
                print(f"{j+1}. {option}")
            
            # Get user's answer
            try:
                answer = int(input("\nEnter your choice (1-4): "))
                if answer < 1 or answer > 4:
                    print("Invalid choice. Please enter a number between 1 and 4.")
                    time.sleep(2)
                    continue
            except ValueError:
                print("Invalid input. Please enter a number.")
                time.sleep(2)
                continue
            
            self.user_stats["total_attempts"] += 1
            
            # Check if the answer is correct
            if answer - 1 == correct_index:
                print("\n✓ Correct!")
                correct_count += 1
                self.user_stats["correct_answers"] += 1
                
                # If this was a missed word and they got it right, remove from missed words
                if use_missed_words and word_data in self.missed_words:
                    self.missed_words.remove(word_data)
            else:
                print("\n✗ Incorrect!")
                # Add to missed words if not already there and not already practicing missed words
                if not use_missed_words and word_data not in self.missed_words:
                    self.missed_words.append(word_data)
            
            # Display word information
            self.display_word_info(word_data)
            input("Press Enter to continue...")
        
        # Save progress
        self.save_data()
        self.save_stats()
        
        # Show session results
        self.clear_screen()
        print(f"\nSession complete! You got {correct_count} out of {total_count} correct.")
        print(f"Overall accuracy: {self.user_stats['correct_answers']}/{self.user_stats['total_attempts']} " +
              f"({int(self.user_stats['correct_answers']/self.user_stats['total_attempts']*100)}%)")
        
        if self.missed_words:
            print(f"\nYou have {len(self.missed_words)} words to review.")
        
        input("\nPress Enter to return to the main menu...")

    def show_menu(self):
        """Display the main menu and handle user choices"""
        while True:
            self.clear_screen()
            print("\n===== VOCABULARY PRACTICE GAME =====\n")
            print("1. Start Regular Practice")
            print("2. Practice Missed Words")
            print("3. Add New Word")
            print("4. View Statistics")
            print("5. Exit")
            
            try:
                choice = int(input("\nEnter your choice (1-5): "))
                
                if choice == 1:
                    self.practice_session()
                elif choice == 2:
                    self.practice_session(use_missed_words=True)
                elif choice == 3:
                    self.add_new_word()
                elif choice == 4:
                    self.show_statistics()
                elif choice == 5:
                    print("\nThank you for practicing vocabulary! Goodbye!")
                    break
                else:
                    print("Invalid choice. Please enter a number between 1 and 5.")
                    time.sleep(2)
            except ValueError:
                print("Invalid input. Please enter a number.")
                time.sleep(2)

    def add_new_word(self):
        """Add a new vocabulary word"""
        self.clear_screen()
        print("\n===== ADD NEW VOCABULARY WORD =====\n")
        
        word = input("Enter the word: ")
        definition = input("Enter the definition: ")
        root = input("Enter the word root/etymology: ")
        usage = input("Enter a usage example: ")
        
        print("\nEnter 4 multiple-choice options:")
        print("(Make sure one of them matches or contains part of the definition)")
        options = []
        for i in range(4):
            option = input(f"Option {i+1}: ")
            options.append(option)
        
        # Verify that at least one option matches part of the definition
        has_match = False
        for option in options:
            if option.lower() in definition.lower() or definition.lower() in option.lower():
                has_match = True
                break
        
        if not has_match:
            print("\nWarning: None of your options seem to match the definition.")
            print("This may cause issues with identifying the correct answer.")
            print("Please make sure one option contains words from the definition.")
            if input("Continue anyway? (y/n): ").lower() != 'y':
                print("Word not added. Please try again.")
                input("\nPress Enter to return to the main menu...")
                return
        
        self.add_word(word, definition, root, usage, options)
        input("\nWord added successfully! Press Enter to continue...")

    def show_statistics(self):
        """Display user statistics"""
        self.clear_screen()
        print("\n===== YOUR STATISTICS =====\n")
        
        print(f"Total attempts: {self.user_stats['total_attempts']}")
        if self.user_stats['total_attempts'] > 0:
            accuracy = (self.user_stats['correct_answers'] / self.user_stats['total_attempts']) * 100
            print(f"Correct answers: {self.user_stats['correct_answers']}")
            print(f"Accuracy: {accuracy:.1f}%")
        
        print(f"Words to review: {len(self.missed_words)}")
        
        if self.user_stats['last_session']:
            print(f"Last session: {self.user_stats['last_session']}")
        
        input("\nPress Enter to return to the main menu...")

if __name__ == "__main__":
    game = VocabularyGame()
    game.show_menu()
