from tkinter import *
import time

# Define the questions, options, and answers
questions = [
    "1. What is the correct syntax to output \"Hello World\" in C?",
    "2. How do you insert COMMENTS in C code?",
    "3. Which data type is used to create a variable that should store text?",
    "4. How do you create a variable with the numeric value 5?",
    "5. How do you create a variable with the floating number 2.8?",
    "6. Which operator is used to add together two values?",
    "7. Which character is used to indicate the end of a statement?",
    "8. Which header file is required to use the printf function?",
    "9. How do you create a function in C?",
    "10. How do you call a function named \"myFunction\"?",
    "11. How do you create a loop that executes a block of code as long as a specified condition is true?",
    "12. Which keyword is used to return a value inside a function?",
    "13. How do you start writing a while loop in C?",
    "14. How do you start writing a for loop in C?",
    "15. Which keyword is used to create a structure?",
    "16. Which keyword is used to define a constant variable?",
    "17. How do you create a pointer variable?",
    "18. How do you allocate memory dynamically in C?",
    "19. How do you free allocated memory in C?",
    "20. Which function is used to compare two strings?",
    "21. Which function is used to concatenate two strings?",
    "22. How do you declare an array of 10 integers?",
    "23. How do you access the first element of an array?",
    "24. How do you get the length of an array?",
    "25. Which keyword is used to break out of a loop?",
    "26. Which keyword is used to continue to the next iteration of a loop?",
    "27. How do you write an if statement in C?",
    "28. How do you write an if-else statement in C?",
    "29. How do you write a switch statement in C?",
    "30. How do you write a case in a switch statement?",
    "31. Which function is used to read a single character from the console?",
    "32. Which function is used to read a line of text from the console?",
    "33. How do you open a file in read mode?",
    "34. How do you open a file in write mode?",
    "35. How do you close a file?",
    "36. How do you read data from a file?",
    "37. How do you write data to a file?",
    "38. How do you declare a union?",
    "39. Which keyword is used to exit a program?",
    "40. How do you create an enumeration?",
    "41. How do you create a macro?",
    "42. How do you include a standard library header file?",
    "43. Which function is used to allocate a block of memory?",
    "44. Which function is used to reallocate a block of memory?",
    "45. How do you print a formatted string?",
    "46. Which function is used to generate a random number?",
    "47. How do you convert a string to an integer?",
    "48. How do you convert a string to a floating point number?",
    "49. Which keyword is used to define a macro?",
    "50. How do you comment multiple lines in C?"
]

options = [
    ['printf("Hello World");', 'System.out.print("Hello World");', 'count << "Hello World";', 'print("Hello World")'],
    ['// This is a comment', '/* This is a comment */', '<!-- This is a comment -->', '# This is a comment'],
    ['int', 'char', 'float', 'string'],
    ['int x = 5;', 'x = 5;', 'int x == 5;', 'num x = 5;'],
    ['float x = 2.8;', 'x = 2.8;', 'double x = 2.8;', 'decimal x = 2.8;'],
    ['+', '*', '&', '%'],
    ['.', '!', ';', ':'],
    ['stdio.h', 'stdlib.h', 'conio.h', 'string.h'],
    ['function myFunction() {}', 'myFunction() {}', 'void myFunction() {}', 'def myFunction() {}'],
    ['myFunction();', 'call myFunction();', 'myFunction{};', 'execute myFunction();'],
    ['for', 'while', 'loop', 'each'],
    ['return', 'void', 'break', 'continue'],
    ['while (condition) {}', 'while x > y {}', 'while (x > y) {}', 'while x > y {}'],
    ['for (i = 0; i < 10; i++) {}', 'for i in range(10) {}', 'foreach (i = 0; i < 10; i++) {}', 'for i = 0 to 10 {}'],
    ['structure', 'struct', 'union', 'enum'],
    ['define', 'constant', 'const', 'final'],
    ['int* ptr;', 'pointer int;', 'int ptr;', 'int pointer;'],
    ['malloc()', 'alloc()', 'memory()', 'allocate()'],
    ['free()', 'release()', 'dealloc()', 'delete()'],
    ['strcmp()', 'strcompare()', 'strcomp()', 'compare()'],
    ['strcat()', 'strcombine()', 'strmerge()', 'strjoin()'],
    ['int arr[10];', 'array int[10];', 'int array[10];', 'int[10] arr;'],
    ['arr[1];', 'arr(1);', 'arr{1};', 'arr[0];'],
    ['sizeof(arr)/sizeof(arr[0]);', 'length(arr);', 'arr.length;', 'arr.size;'],
    ['break', 'exit', 'stop', 'leave'],
    ['next', 'skip', 'continue', 'repeat'],
    ['if (condition) {}', 'if x > y {}', 'if condition: {}', 'if x > y then {}'],
    ['if (condition) {} else {}', 'if x > y {} else {}', 'if (condition): {} else: {}', 'if x > y then {} else {}'],
    ['switch(expression) {}', 'switch (expression) {}', 'case(expression) {}', 'switch expression {}'],
    ['case value:', 'case: value', 'case = value', 'case value;'],
    ['getchar()', 'get()', 'input()', 'read()'],
    ['gets()', 'getline()', 'input()', 'fgets()'],
    ['fopen(filename, "r");', 'open(filename, "r");', 'file.open("filename", "r");', 'file(filename, "r");'],
    ['fopen(filename, "w");', 'open(filename, "w");', 'file.open("filename", "w");', 'file(filename, "w");'],
    ['fclose(file);', 'close(file);', 'file.close();', 'file.close(file);'],
    ['fread()', 'read()', 'fgets()', 'fscanf()'],
    ['fwrite()', 'write()', 'fputs()', 'fprintf()'],
    ['union myUnion {}', 'union myUnion;', 'union: myUnion {}', 'myUnion union {}'],
    ['exit()', 'terminate()', 'stop()', 'end()'],
    ['enum myEnum {}', 'enum: myEnum {}', 'enumerate myEnum {}', 'enum myEnum;'],
    ['#define', 'define', 'macro', 'def'],
    ['#include <filename>', 'import filename', 'include filename', 'require filename'],
    ['malloc()', 'calloc()', 'alloc()', 'allocate()'],
    ['realloc()', 'remalloc()', 'realocate()', 'reallocate()'],
    ['printf()', 'format()', 'print()', 'fprint()'],
    ['rand()', 'random()', 'randnum()', 'generate()'],
    ['atoi()', 'strtoint()', 'integer()', 'int()'],
    ['atof()', 'strtofloat()', 'float()', 'strtof()'],
    ['#define', 'define', 'macro', 'def'],
    ['/* This is a comment */', '// This is a comment', '# This is a comment', '<!-- This is a comment -->']
]

answers = [
    'printf("Hello World");', '/* This is a comment */', 'char', 'int x = 5;',
    'float x = 2.8;', '+', ';', 'stdio.h', 'void myFunction() {}', 'myFunction();',
    'while', 'return', 'while (condition) {}', 'for (i = 0; i < 10; i++) {}',
    'struct', 'const', 'int* ptr;', 'malloc()', 'free()', 'strcmp()', 'strcat()',
    'int arr[10];', 'arr[0];', 'sizeof(arr)/sizeof(arr[0]);', 'break', 'continue',
    'if (condition) {}', 'if (condition) {} else {}', 'switch (expression) {}',
    'case value:', 'getchar()', 'fgets()', 'fopen(filename, "r");',
    'fopen(filename, "w");', 'fclose(file);', 'fgets()', 'fputs()',
    'union myUnion {}', 'exit()', 'enum myEnum {}', '#define',
    '#include <filename>', 'malloc()', 'realloc()', 'printf()', 'rand()',
    'atoi()', 'atof()', '#define', '/* This is a comment */'
]

current_question = 0
score = 0
timer = 600
user_choices = []

root = Tk()
root.title("C Language Quiz")
root.geometry("800x500")

canvas = Canvas(root)
scroll_y = Scrollbar(root, orient="vertical", command=canvas.yview)
scroll_frame = Frame(canvas)

canvas.create_window((0, 0), window=scroll_frame, anchor='nw')
canvas.config(yscrollcommand=scroll_y.set)
scroll_y.pack(fill='y', side='right')
canvas.pack(fill='both', expand=True, side='left')

def next_question():
    global current_question
    if current_question < len(questions):
        user_answer.set(None)
        question_label.config(text=questions[current_question])
        for i in range(4):
            radio_buttons[i].config(
                text=options[current_question][i],
                value=options[current_question][i]
            )
        canvas.update_idletasks()
        canvas.config(scrollregion=canvas.bbox('all'))
    else:
        end_quiz()

def check_answer():
    global current_question, score
    selected_option = user_answer.get()
    user_choices.append(selected_option)
    if selected_option == answers[current_question]:
        score += 1
    current_question += 1
    next_question()

def countdown():
    global timer
    if timer > 0:
        timer -= 1
        timer_label.config(text=f"Time left: {timer} seconds")
        root.after(1000, countdown)
    else:
        end_quiz()

def end_quiz():
    for widget in scroll_frame.winfo_children():
        widget.pack_forget()
    for i in range(len(questions)):
        Label(scroll_frame, text=questions[i]).pack()
        Label(scroll_frame, text=f"Your answer: {user_choices[i]}",
              fg='green' if user_choices[i] == answers[i] else 'red').pack()
        Label(scroll_frame, text=f"Correct answer: {answers[i]}",
              fg='green').pack()
    result_label.config(text=f"Your score is {score} out of {len(questions)}")
    result_label.pack()

question_label = Label(scroll_frame, text="", font=('Helvetica', 16))
question_label.pack(pady=(50, 20))

user_answer = StringVar()

radio_buttons = [
    Radiobutton(scroll_frame, text="", variable=user_answer, value="", font=('Helvetica', 12)),
    Radiobutton(scroll_frame, text="", variable=user_answer, value="", font=('Helvetica', 12)),
    Radiobutton(scroll_frame, text="", variable=user_answer, value="", font=('Helvetica', 12)),
    Radiobutton(scroll_frame, text="", variable=user_answer, value="", font=('Helvetica', 12))
]

for rb in radio_buttons:
    rb.pack(anchor=W)

submit_button = Button(scroll_frame, text="Submit", command=check_answer, font=('Helvetica', 14))
submit_button.pack(pady=20)

timer_label = Label(scroll_frame, text=f"Time left: {timer} seconds", font=('Helvetica', 14))
timer_label.pack()

result_label = Label(scroll_frame, text="", font=('Helvetica', 16))

next_question()
countdown()
root.mainloop()
