# Menu

## Menu Control Enum

* EXIT\_MENU

## Line Iterator Class

* List of words

### Constructor

1. Takes a string.
2. Split the string with space, reverse it, and save it into list of words in self

### Next

1. Takes a number, n, which will be the length of the line to come out.
2. Create a number called current line length, and set it equal to 0
3. Create a list called words, which will be empty
4. While the length of the last word in the list plus the current line length is smaller than or equal to length of the line
	1. Add the length of the last word plus one (space) to the current line length variable
	2. Pop the word from the list of words in self, add it to the words list
5. Join the words list with space, return it as a string

## Menu Base Class

* Options (dictionary(int, string))

### Constructor

1. Takes a dictionary, with the key being the option key the user to chose from and the value being a string of what’s being printed for that key

### Run

1. While true:  
	1. Print the menu  
	2. Get an integer input  
		1. If failed, then warn the user, pause, and then continue the loop
	3. Check if the key exist in the options dict. If not, warn the user, pause,  and then continue the loop  
	4. Handle the option, passing in the option the user inputted  
	5. If the result of that function call is equal to the exit menu option in menu control, then break the loop

### Print Row (Static)

1. Takes a string, which is the content to print, default to an empty string, the option as an int, default to None, a row width int, default to 50, and a print separator row bool, which defaults to false  
2. If separator row bool is true, then print “\*” row width times, and return  
3. Create an option string, which is “{option}. ” if option is not none, otherwise it’s an empty string
4. Split the string into a list of words
5. Create a str\_len\_to\_print\_per\_row int, set it equal to row width \- 4 \- len(option\_str).  
6. Create a str\_len\_printed int, set it to 0  
7. While str\_len\_printed is less than the length of the string  
	1. Print a format string: `“* {option_str}{str[str_len_printed:str_len_printed + str_len_to_print_per_row]:<{str_len_to_print_per_row}} *”`
	2. Replace all char in option\_string to a space  
	3. Add str\_len\_to\_print\_per\_row to str\_len\_printed

### Print Menu

1. Print a separator row  
2. Print through all the options, using the print row function  
3. Print a separator row

### Handle Option

1. An abstract method that takes an int as parameter, and returns the menu control enum or none

## Main Menu Class (Inherit Menu)

### Constructor

1. Takes a dictionary which is going to be the current user info
2. Pass in dict to super:  
	1. 1: Generate new task  
	2. 0: Quit

### Print Menu Content

1. Print the user's name and the number of flight points from the current user
2. Print separator row
3. Call super print menu content

### Handle Option

1. Case 1 (Generate new task):
	1. 
2. Case 9 (Logout):
	1. Delete the user-session file json, as well as remove the row from the database containing that session.
	2. Exit the menu

## Authentication Menu (Inherit Menu)

### Constructor

1. Call super with these options:  
	1. 1: Log in
	2. 2: Sign up
	3. 0: Exit

### Handle Option

1. Match the option
2. Case 1:
	1. Ask the user to input an email, and save it into a variable
	2. Ask the user to input a password, and save it into a variable. Make sure to use password input. ([python - How do I convert a password into asterisks while it is being entered? - Stack Overflow](https://stackoverflow.com/questions/35805078/how-do-i-convert-a-password-into-asterisks-while-it-is-being-entered))
	3. Query through the users table, try to match the user with that email and password.
	4. If it doesn't exist, then say "invalid email or password", pause, and then end the function.
	5. Create a JWT with the user id, save it into the `user-session` file.
3. Case 2:
	1. Ask the user to input their email
	2. Ask the user to input their first name
	3. Ask the user to input their last name
	4. Ask the user to input their password, with password input
	5. Try to insert to the user table with the given email, first name, last name, and password (hashed)
		1. If failed, then tell the user that the email they chose already exists in the database
			1. It's the only reason the insertion could fail, for now.
	6. Create a JWT with the user id, save it into the `user-session` file.
4. Case 0:
	1. Exit