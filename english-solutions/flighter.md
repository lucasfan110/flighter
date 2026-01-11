# Flighter

1. Initialize the database
2. Run an infinite loop
   1. Authenticate user, save it to a variable
   2. Create a main menu class, passing in the user dict
   3. Run the main menu

## Pause

1. Call the input function, printing “Press enter to continue…”

## Init Database

1. Create the database if not exist, with the info in the [database.md](database.md) file

## Get User ID From Session

1. A function that takes a user session token, returns a user id or None
2. Query through the database, and find the row with that session token.
   1. If it doesn't exist, then return None
3. Check if the token is expired
   1. If it is, then return None
4. Get the user id from the session, and return it

## Get User From Session

1. A function that takes a user session token, and returns a dictionary or None
2. Get the user id from the session. If it's none, then return none
3. Query through the user table with that user id
4. If it doesn't exist, then return None
5. Return the user queried.

## Authenticate User

1. Enter an infinite loop
   1. Read the `user-session.json` file from the app data folder
   2. If the `user-session.json` file doesn't exist, then enter authentication menu, and then restart the loop
   3. The file contains a session token. Get the user that the session is referring to
      1. If it's none, then delete the `user-session.json` file, and then restart the loop
   4. Return the user

## Logout

1. Get the session token from the json file
2. Delete the row with that token in the session table
3. Delete the session token file