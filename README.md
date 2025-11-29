# Word-Guessing-Game In Python
Creating a program to aid players in guessing their words. This program will have 4 different analyses it can do on the words provided in a file of all five letter English words. 
PURPOSE OF THE ASSIGNMENT
The purpose of this assignment is to give you practice with

Input & output
Decision making
Looping
Function design and implementation
Error checking
Lists
Reading from files
Writing to files
REQUIREMENTS ANALYSIS
The first stage in your programming assignment is the requirements analysis stage. You need to make sure you understand the below requirements for what needs to be included in your program.

Your program must read in and store all 5 letter words in a list. Then give the user the following options to choose from:

Save to a file all words that have a user chosen letter in the word
Save to a file all words that have a user chosen letter in a user specified position in the word
Save to a file all words that have a user specified number of vowels in it
Another option of your own design
These tasks can all help a user figure out what word to guess while playing Wordle, without completely solving the game for them.

The game should allow the user to choose another option after a task is completed or choose to quit the program. They can keep choosing tasks until they choose to quit.

Files
You have an input file provided to you in your repository that contains a list of all 5 letter English words. You can open the file in PyCharm to understand its format.

Each task for your program to complete requires writing data to a file. You should never write to the same file that was your input file, as you will overwrite it. Allow the user to choose the name of the file to output to. You can see in PyCharm if it worked, as the file should appear in your files list and you should be able to open it to see the contents. See the demonstration in class as a reminder; you can re-watch the class discussion on Panopto.

You should use all error checking that we've learned about for interacting with files.

All Words that Have a User Chosen Letter in the Word
This task is the most straightforward of your tasks. The user will provide a single letter to you. You will then find and output every word that has that letter anywhere in the word.

All Words that Have a User Chosen Letter in a Specified Location
This task builds on the first task, but instead of the letter appearing anywhere in the word, you need to output every word that has the letter in a very specific location. The user provides a single letter, and what location in the word it appears in. Make sure you give clear instructions to the user on how to denote the letter location (is the first letter 0? 1? something else? They won't know what your program expects unless you tell them).

All Words that Have a User Specified Number of Vowels
Supposedly, a good way to play Wordle is to use a word with lots of vowels as your first guess. For this task you will let the user choose how many vowels they want in their word, and then output all words that have that number of vowels. This task is the hardest of the required tasks, so think about it after you've reasoned through the others. Recall that vowels in English are the letters a, e, i, o, and u.

Another Option of Your Own Design
There are many other ways you could choose words from the list other than the 3 above. Design your own task for this part of the assignment. You could build on any of the above tasks to make them more complicated, or do something unrelated. Here is a chance to put a unique spin on your program.

Your professor will let you know if your task is an OK choice during the design grading. Be sure to look at your design grade document to see any feedback they give you on your choice.

User Choices
The user gets to choose the following in your program:

The name of the input file
Which option from the 4 tasks the program should complete
The name of the output file to save the results
Which task they want to do, including the option to quit the program
Your program should follow rule 7 for those 4 inputs: All input is considered evil until proven otherwise. i.e., you need to have some error checking.

The user will also give input on the information needed for individual tasks, such as the letter or location. That input should only be asked for when that task has been chosen. You do not need to error check the letter inputs, but you should ensure your program does not crash if the user gives an invalid location for Task 2.

Iterative development
The best way to design a program is to use iterative development. This means get it working in pieces. For instance, get your program to read the data into a list. Only once that works, figure out how to solve one task. First htink about how to solve that task without writing output to a file, then figure out how to add that part in. Then do the same process for the next task.

General design requirements
Recall that user input should generally happen in main, then passed as a parameter to the function that will do the work.

DESIGN
The second stage is to design your solution based on the requirements:

Determine the tasks being accomplished in your program. Each of these should be a function. If you find yourself writing the same steps in many places, that is usually a good sign that those steps should be in their own function. A group of steps that are highly related to each other also should be a function. Error checking loops should always be in a function that is called any time that type of error checking is needed.
Write an algorithm for each function. This algorithm includes parameters, calculations, and returned values. No code other than import statements and the call to main should exist outside of a function.
Make the main part of your program be in a “main” function. The main function never takes parameters, and does not return anything. The main function will call most of your other functions.
Double check that you included all of the requirements.
