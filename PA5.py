#programmer: Angela Tierney
#course: CS151.01, Dr. Kenyon
#due date: 4/12/2023
#problem statement: you will be creating a program to aid players in guessing their words. Your program will have four different analyses it can do on the words provided in a file of all five letter English words.
#data in: title of file, vowels/word location-guesses
#data out: file/vowel/location
#credits: notes in class
#input file: 5letterwords.txt

#step 1
import random
#step 2
def intro():
    print('welcome to this program!')
    print('this program is like wordle. you will have to guess a word ') #how many tries
    filename=('before you start, enter the is the filename: ')
#does not have to return anything


#step 3
def file_letter():
    with open('5letterwords.txt') as f:
        word_list =f.read().splitlines()
    random_word = random.choice(word_list)
    print(f"hint: the word is {len(random_word)} letters long")
    return word_list

#step 4
def location(): #no parameters needed
    while True: #ask user to guess 5 letter word
        guess= input('guess the location(5 letters):')
        if len(guess)!= 5: #not 5
            print('error! your guess must be a 5-letter word')
        else:#returns if guess is about 5 letter word
            return guess

#step 5
def vowels(word_list):
    res = [] #empty list
    vowel_set= {'a', 'e', 'i', 'o', 'u'}
    vowel_num = input('how many vowels do you want? needs to be 5 or less vowels:  ')
    while not isinstance(vowel_num, int) and vowel_num>5:
        vowel_num=input("it has to be an interger number. has to be less than 5. try again")
    for word in word_list:
        vowel_count = 0
        for char in word:
            if char in vowel_set:
                vowel_count +=1
            if vowel_count == vowel_num:
                res.append(vowels)
    return res #returns the list to the user


#step 6
def open_close(answer_list):
    filename=input('enter a filename: ')
    try:
        with open(filename, 'w') as f:
            for answer in answer_list:
                f.wrote(answer + "/n")
    except IOError:
        print(f'error: could nt write to file {filename}')
    else:
        f.close()
    print("words have been written to the file", filename)

#step 7
def close_file(file_handler):
    try:
        file_handler.close()
    except AttributeError:
        print('error: invalid file handler')
    except Exception as e:
        print(f'error: {e}')
    else:
        print('file close succesfully')

#step 8
def find_words_with_given_letter(word_list):
    letter = input("provide a letter")
    while not letter.lower().isalpha():
        letter = input("letter must be a letter in the english alphabet. enter again")
    res = []
    for word in word_list:
        if letter in word:
            res.append(word) #order of words in word
    return res

#step 9
def find_words_with_letter_in_position(word_list):
    res = []
    letter = input("provide a letter")
    while not letter.lower().isalpha(): #error checking
        letter = input("letter must be a letter in the english alphabet. enter again")
    position = input("provide position of letter")
    while not isinstance(position, int) or position > 5: #posiiton not between 1 to 5
        position = input("position must be an integer between 1 and 5")
    for word in word_list:
        for i, char in enumerate(word):
            if char == letter and i +1 == position:
                res.append(word) #order of letters in word
    return res

#step 10
#main

def main():
    filename = intro()
    word_list = file_letter()
    while True:
        print('please select option: ')
        print('1. find all words with a given letter.')
        print('2. find words that have a certain letter in a specified position')
        print('3. find words with a certain number of vowels')
        print('4. quit')
        choice = input('enter your choice: ')
        words = []  #the choice will have a certain funtion it will call
        if choice == '1':
            words = find_words_with_given_letter(word_list)
            # TODO save words to a file
        elif choice == '2':
            words = find_words_with_letter_in_position(word_list)
        elif choice == '3':
            words = vowels(word_list)
        else:
            print("you have chosen to quick the program or did ont enter an interger between 1 and 4. goodbye.")
            exit()
        # write to file
        open_close(words)
    print('thank you for using program!')

main()
#the end!