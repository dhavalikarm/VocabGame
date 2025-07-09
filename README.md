# Vocabulary Practice Game

A Python-based vocabulary practice game designed for high school students to improve their vocabulary skills.

## Features

- **Multiple choice vocabulary questions** with randomized answer positions
- **Spaced repetition system** that tracks words students get wrong for additional practice
- **Etymology learning** with word roots and origins
- **Contextual learning** through usage examples
- **Progress tracking** with statistics on performance
- **Expandable database** allowing students to add their own vocabulary words

## How It Works

1. The game presents vocabulary words and asks for their definitions
2. Students choose from 4 multiple-choice options
3. After answering, students see:
   - Whether they were correct
   - The complete word information (definition, root, usage)
4. Words that students get wrong are automatically added to a review list
5. Students can specifically practice just the missed words

## Getting Started

### Prerequisites

- Python 3.x

### Installation

1. Clone this repository:
```
git clone https://github.com/yourusername/vocabulary-game.git
cd vocabulary-game
```

2. Run the game:
```
python vocabulary_game.py
```

## Usage

The game has an intuitive menu system with the following options:

1. **Start Regular Practice**: Practice with all vocabulary words
2. **Practice Missed Words**: Focus only on words you got wrong
3. **Add New Word**: Add your own vocabulary words to the system
4. **View Statistics**: See your progress and accuracy
5. **Exit**: Quit the game

## Data Persistence

The game automatically saves your progress between sessions:
- `vocabulary_data.json`: Stores vocabulary words and missed words
- `vocabulary_stats.json`: Stores user statistics

## Default Vocabulary

The game comes pre-loaded with 10 high school level vocabulary words, including:
- ubiquitous
- ephemeral
- pragmatic
- ambivalent
- eloquent
- meticulous
- benevolent
- juxtapose
- verbose
- tenacious

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Created as an educational tool for high school students
- Inspired by spaced repetition learning techniques
