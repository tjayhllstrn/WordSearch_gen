#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Oct 25 17:08:21 2025

@author: tyler

Word search generator with hidden message functionality
"""

import random
import string
from PIL import Image, ImageDraw, ImageFont
import numpy as np
from typing import List, Tuple, Optional


class WordSearchGenerator:
    def __init__(self, height: int, width: int):
        self.height = height
        self.width = width
        self.grid = [['' for _ in range(width)] for _ in range(height)]
        self.used_positions = set()
        
    def can_place_word(self, word: str, row: int, col: int, direction: str) -> bool:
        """Check if a word can be placed at the given position and direction"""
        if direction == 'horizontal':
            if col + len(word) > self.width:
                return False
            for i, char in enumerate(word):
                if (row, col + i) in self.used_positions and self.grid[row][col + i] != char:
                    return False
        elif direction == 'horizontal_reverse':
            if col - len(word) < -1:
                return False
            for i, char in enumerate(word):
                if (row, col - i) in self.used_positions and self.grid[row][col - i] != char:
                    return False
        elif direction == 'vertical':
            if row + len(word) > self.height:
                return False
            for i, char in enumerate(word):
                if (row + i, col) in self.used_positions and self.grid[row + i][col] != char:
                    return False
        elif direction == 'vertical_reverse':
            if row - len(word) < -1:
                return False
            for i, char in enumerate(word):
                if (row - i, col) in self.used_positions and self.grid[row - i][col] != char:
                    return False
        elif direction == 'diagonal_down':
            if row + len(word) > self.height or col + len(word) > self.width:
                return False
            for i, char in enumerate(word):
                if (row + i, col + i) in self.used_positions and self.grid[row + i][col + i] != char:
                    return False
        elif direction == 'diagonal_down_reverse':
            if row - len(word) < -1 or col - len(word) < -1:
                return False
            for i, char in enumerate(word):
                if (row - i, col - i) in self.used_positions and self.grid[row - i][col - i] != char:
                    return False
        elif direction == 'diagonal_up':
            if row - len(word) < -1 or col + len(word) > self.width:
                return False
            for i, char in enumerate(word):
                if (row - i, col + i) in self.used_positions and self.grid[row - i][col + i] != char:
                    return False
        elif direction == 'diagonal_up_reverse':
            if row + len(word) > self.height or col - len(word) < -1:
                return False
            for i, char in enumerate(word):
                if (row + i, col - i) in self.used_positions and self.grid[row + i][col - i] != char:
                    return False
        
        return True
    
    def place_word(self, word: str, row: int, col: int, direction: str) -> bool:
        """Place a word in the grid at the given position and direction"""
        if not self.can_place_word(word, row, col, direction):
            return False
        
        positions = []
        if direction == 'horizontal':
            for i, char in enumerate(word):
                self.grid[row][col + i] = char
                positions.append((row, col + i))
        elif direction == 'horizontal_reverse':
            for i, char in enumerate(word):
                self.grid[row][col - i] = char
                positions.append((row, col - i))
        elif direction == 'vertical':
            for i, char in enumerate(word):
                self.grid[row + i][col] = char
                positions.append((row + i, col))
        elif direction == 'vertical_reverse':
            for i, char in enumerate(word):
                self.grid[row - i][col] = char
                positions.append((row - i, col))
        elif direction == 'diagonal_down':
            for i, char in enumerate(word):
                self.grid[row + i][col + i] = char
                positions.append((row + i, col + i))
        elif direction == 'diagonal_down_reverse':
            for i, char in enumerate(word):
                self.grid[row - i][col - i] = char
                positions.append((row - i, col - i))
        elif direction == 'diagonal_up':
            for i, char in enumerate(word):
                self.grid[row - i][col + i] = char
                positions.append((row - i, col + i))
        elif direction == 'diagonal_up_reverse':
            for i, char in enumerate(word):
                self.grid[row + i][col - i] = char
                positions.append((row + i, col - i))
        
        self.used_positions.update(positions)
        return True
    
    def place_words(self, words: List[str], max_attempts: int = 1000) -> List[str]:
        """Place all words in the grid"""
        directions = ['horizontal', 'horizontal_reverse', 'vertical', 'vertical_reverse', 
                     'diagonal_down', 'diagonal_down_reverse', 'diagonal_up', 'diagonal_up_reverse']
        placed_words = []
        failed_words = []
        
        for word in words:
            word = word.upper().replace(' ', '')
            placed = False
            attempts = 0
            
            while not placed and attempts < max_attempts:
                direction = random.choice(directions)
                row = random.randint(0, self.height - 1)
                col = random.randint(0, self.width - 1)
                
                if self.place_word(word, row, col, direction):
                    placed = True
                    placed_words.append(word)
                else:
                    attempts += 1
            
            if not placed:
                failed_words.append(word)
        
        return failed_words
    
    def fill_with_hidden_message(self, unused_letters: List[str], prompt: bool=True) -> str:
        """Fill empty spaces with unused letters to form hidden message"""
        # Flatten unused letters into a single string
        
        # Count empty spaces before filling
        empty_slots = 0
        for row in range(self.height):
            for col in range(self.width):
                if self.grid[row][col] == '':
                    empty_slots += 1
        
        if prompt == True:
            cont = "yes"
            while cont=="yes":
                hidden_message = str(input(f"There are {empty_slots} empty spaces in the grid. Please enter the hidden message: ")).upper().replace(' ', '')
                print(hidden_message)
                cont = input(f"There are {len(hidden_message)} characters in your message. Try Again? Enter yes: ")

        else:
            hidden_message = ''.join(unused_letters).upper().replace(' ', '')
        
        # Fill empty positions with letters from hidden message
        message_index = 0
        for row in range(self.height):
            for col in range(self.width):
                if self.grid[row][col] == '':
                    if message_index < len(hidden_message):
                        self.grid[row][col] = hidden_message[message_index]
                        message_index += 1
                    else:
                        # Fill remaining spaces with random letters
                        self.grid[row][col] = random.choice(string.ascii_uppercase)
        
        return hidden_message[:message_index]
    
    def generate_png(self, output_filename: str, word_list: List[str], hidden_message: str):
        """Generate PNG image of the word search"""
        # Calculate cell size based on grid dimensions
        cell_size = max(30, min(50, 800 // max(self.width, self.height)))
        img_width = self.width * cell_size + 100
        img_height = self.height * cell_size + 200
        
        # Create image with white background
        img = Image.new('RGB', (img_width, img_height), 'white')
        draw = ImageDraw.Draw(img)
        
        # Try to use a nice font, fallback to default if not available
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 16)
            title_font = ImageFont.truetype("/System/Library/Fonts/Arial.ttf", 20)
        except:
            font = ImageFont.load_default()
            title_font = ImageFont.load_default()
        
        # Draw title
        title = "Word Search Puzzle"
        title_bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = title_bbox[2] - title_bbox[0]
        draw.text(((img_width - title_width) // 2, 20), title, fill='black', font=title_font)
        
        # Draw grid
        start_x = 50
        start_y = 80
        
        for row in range(self.height):
            for col in range(self.width):
                x = start_x + col * cell_size
                y = start_y + row * cell_size
                
                # Draw cell background
                draw.rectangle([x, y, x + cell_size - 2, y + cell_size - 2], 
                             outline='black', fill='white')
                
                # Draw letter
                if self.grid[row][col]:
                    letter = self.grid[row][col]
                    letter_bbox = draw.textbbox((0, 0), letter, font=font)
                    letter_width = letter_bbox[2] - letter_bbox[0]
                    letter_height = letter_bbox[3] - letter_bbox[1]
                    
                    letter_x = x + (cell_size - letter_width) // 2
                    letter_y = y + (cell_size - letter_height) // 2
                    
                    draw.text((letter_x, letter_y), letter, fill='black', font=font)
        
        # Draw word list
        word_list_y = start_y + self.height * cell_size + 20
        draw.text((start_x, word_list_y), "Words to find:", fill='black', font=title_font)
        
        word_list_text = ", ".join(word_list)
        draw.text((start_x, word_list_y + 30), word_list_text, fill='black', font=font)
        
        # Draw hidden message info
        if hidden_message:
            message_y = word_list_y + 60
            draw.text((start_x, message_y), f"Hidden message: {hidden_message}", 
                     fill='red', font=font)
        
        # Save image
        img.save(output_filename)
        print(f"Word search saved as {output_filename}")


def generate_word_search(words: List[str], unused_letters: List[str], 
                        height: int, width: int, output_filename: str = "wordsearch.png") -> str:
    """
    Generate a word search puzzle with hidden message
    
    Args:
        words: List of words to hide in the puzzle
        unused_letters: List of letters that will form the hidden message
        height: Height of the word search grid
        width: Width of the word search grid
        output_filename: Name of the output PNG file
    
    Returns:
        The hidden message that was created
    """
    # Validate inputs
    if not words:
        raise ValueError("Word list cannot be empty")
    if not unused_letters:
        raise ValueError("Unused letters list cannot be empty")
    if height <= 0 or width <= 0:
        raise ValueError("Height and width must be positive")
    
    # Check if grid is large enough for the longest word
    max_word_length = max(len(word.replace(' ', '')) for word in words)
    if max_word_length > min(height, width):
        raise ValueError(f"Grid too small for word of length {max_word_length}")
    
    # Create word search generator
    generator = WordSearchGenerator(height, width)
    
    # Place words in the grid
    failed_words = generator.place_words(words)
    if failed_words:
        print(f"Warning: Could not place these words: {failed_words}")
    
    # Fill remaining spaces with hidden message
    hidden_message = generator.fill_with_hidden_message(unused_letters)
    
    # Generate PNG
    generator.generate_png(output_filename, words, hidden_message)
    
    return hidden_message


if __name__ == "__main__":
    # Example usage
    words = ["ARMOR","BREASTPLATE", "GOD", "TRUTH", "GOSPEL", "RIGHTEOUSNESS", "PEACE", "FAITH", "SALVATION", "SPIRIT", "STRENGTH", "SHIELD", "EVIL", "HELMET", "POWER", "BELT", "WORD", "PRAYER", "VICTORY", "STAND", "SWORD"]

    unused_message = "STAND WITH COURAGE AND FAITH TO DEFEAT THE EVIL POWERS OF DARKNESS"
    unused_letters = list(unused_message.upper().replace(' ', ''))
    height = 14
    width = 14
    
    try:
        hidden_message = generate_word_search(words, unused_letters, height, width)
        print(f"Generated word search with hidden message: '{hidden_message}'")
    except Exception as e:
        print(f"Error: {e}")

