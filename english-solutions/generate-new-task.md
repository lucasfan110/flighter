# Generate New Tasks

## Ideas

* Okay... this is going to be a tad bit complicated
* Basically, first of all, the user's gonna have to chose the continent that they want to work with. 
	* I think for this, the program can prompt the user, letting them input what continents they want
	* Defaults to all of the continents
* I think it's just for my own personal preferences, but I also want to ask the user whether if they only want to generate a day time flight. 
* I also want to incorporate AI into this, so that the AI can generate a context to make the task feel a little bit more meaningful.
* Ask the user about the minimum and maximum distance
* With that, that should be enough info to generate a task

## Implementation

1. Ask the user to input a continent
2. Ask the user if they want to only have day time departure
3. Ask the user if they only want large airports or both large and medium airports
4. Ask the user to input the minimum and maximum distance (in nautical miles) that they want to flight
5. Generate a new task with the inputted values
6. Display the information
7. Ask the user to save the task, generate a new one, or cancel.
	1. If user wants to save, then exit the loop
	2. Else if the user wants to generate a new one, continue the loop
	3. Else if the user wants to cancel, then terminate the function
8. Save the task into the database

## Generate New Task

1. Filter through the airport table, with only rows that has the continent and the airport size.
2. Enter an infinite loop
	1. Select two random rows from the rows. Check the distance between the two airports are within the distance constraint.
	2. Generate a departure time, based on the user's preference.
	3. Use AI to generate a little story behind this task
3. Return the task as a dictionary

## Input Continent

1. A function that returns the continents the user selected as an array
2. Enter an infinite loop
	1. Print out all the available continents (OC, NA, EU, SA, AF, AS)
	2. Ask the user to input the continents they want, separated by commas, or they can type in all for all the continents.
	3. If the user typed in all, then return all the continents as an array
	4. Split the user input by comma, and trim each value
	5. Check if the value is in the available continents. If not, print an error message, and continue the loop
	6. Return the split string.