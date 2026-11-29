
"""
auth.py - Week 9: Register and log in from the terminal.

This program allows a user to create an account and log in.
It uses bcrypt to protect passwords by hashing them.
The username and hashed password are stored in DATA/users.txt.
"""

# Path is imported to help Python locate files and folders.
# We use it because our users.txt file is inside the DATA folder.
from pathlib import Path

# bcrypt is a Python library used for password security.
# It allows us to hash passwords and check them during login.
import bcrypt


# This creates the location of our users.txt file.
# __file__ represents the location of the current Python file.
# .parent gets the folder containing auth.py.
# We then enter DATA and locate users.txt.
USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


# FUNCTION 1: generate_hash()
# This function takes a normal password and converts it into a hash.
# A hash is a protected version of the password.
# We store the hash instead of storing the actual password.
def generate_hash(password):

    # Passwords are initially stored as normal text (strings).
    # bcrypt works with bytes, so we convert the password into bytes.
    # UTF-8 is the encoding used to convert the text.
    byte_password = password.encode("utf-8")

    # Generate a random salt.
    # A salt is random data added during hashing to make passwords
    # more secure, even when two users have the same password.
    salt = bcrypt.gensalt()

    # hashpw() combines the password bytes with the salt.
    # It creates a secure hash that cannot simply be reversed
    # to reveal the original password.
    hashed = bcrypt.hashpw(byte_password, salt)

    # The hash is returned as bytes by bcrypt.
    # decode("utf-8") converts it back into readable text.
    # We do this because we want to save it in a text file.
    return hashed.decode("utf-8")


# FUNCTION 2: is_valid_hash()
# This function checks whether a password entered during login
# matches the password hash saved during registration.
def is_valid_hash(password, hashed):

    # Convert the entered password into bytes because bcrypt
    # requires bytes when checking passwords.
    #
    # Convert the saved hash into bytes for the same reason.
    #
    # checkpw() compares the password with the stored hash.
    # It returns True if they match, otherwise False.
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )


# FUNCTION 3: user_exists()
# This function checks whether a username has already been registered.
# It prevents two users from registering with the same username.
def user_exists(username, path=USERS_FILE):

    # exists() checks whether the users.txt file is available.
    # If the file does not exist, no users have been saved yet.
    if not path.exists():

        # False means the username has not been found.
        return False

    # Open the users.txt file in read mode.
    # "r" means we only want to read information from the file.
    with open(path, "r") as file:

        # A for loop reads the file one line at a time.
        # Each line contains a username and its password hash.
        for line in file:

            # strip() removes the newline character and extra spaces.
            # split(",", 1) separates the username from the hash
            # using the comma as the separator.
            #
            # stored_name receives the username.
            # The underscore means we ignore the password hash.
            stored_name, _ = line.strip().split(",", 1)

            # lower() converts both usernames to lowercase.
            # This means JOHN and john are treated as the same username.
            if stored_name.lower() == username.lower():

                # Return True because the username already exists.
                return True

    # If the loop finishes without finding the username,
    # it means the username is available.
    return False


# FUNCTION 4: register_user()
# This function creates a new user account.
# It checks the username and password before saving them.
def register_user(username, password, path=USERS_FILE):

    # strip() removes unnecessary spaces at the beginning
    # and end of the username.
    username = username.strip()

    # Check whether the username is empty or contains a comma.
    # A comma is not allowed because it separates the username
    # from the password hash inside our text file.
    if username == "" or "," in username:

        # False means registration has failed.
        # The second value explains why it failed.
        return False, "Username cannot be empty or contain a comma."

    # len() counts the number of characters in the password.
    # We require a minimum of 8 characters for this exercise.
    if len(password) < 8:

        # Stop registration if the password is too short.
        return False, "Password must be at least 8 characters."

    # Call user_exists() to check if somebody already uses this name.
    if user_exists(username, path):

        # Do not allow the same username to register twice.
        return False, "That username is already taken."

    # path.parent refers to the DATA folder.
    # mkdir() creates the folder if it does not exist.
    # exist_ok=True prevents an error if the folder already exists.
    path.parent.mkdir(exist_ok=True)

    # Open users.txt in append mode.
    # "a" means new information is added at the end of the file.
    # It does not delete the users who have already registered.
    with open(path, "a") as file:

        # Save the username, followed by a comma,
        # followed by the hashed password.
        #
        # generate_hash(password) hashes the password before saving it.
        # \n moves the next registered user onto a new line.
        file.write(f"{username},{generate_hash(password)}\n")

    # Return True to show that registration was successful.
    # The message tells the user they can now log in.
    return True, "Registered. You can log in now."


# FUNCTION 5: login_user()
# This function allows an existing user to log into their account.
# It checks both the username and password.
def login_user(username, password, path=USERS_FILE):

    # First, check whether users.txt exists.
    if path.exists():

        # Open the file in read mode because we need
        # to look at the registered usernames and hashes.
        with open(path, "r") as file:

            # Go through every registered user in the file.
            for line in file:

                # Remove the newline and split the information
                # into the saved username and saved password hash.
                stored_name, stored_hash = line.strip().split(",", 1)

                # Compare the username entered by the user
                # with the username stored in the file.
                # strip() removes extra spaces and lower()
                # makes the comparison ignore capital letters.
                if stored_name.lower() == username.strip().lower():

                    # The username matches.
                    # Now call is_valid_hash() to check the password.
                    if is_valid_hash(password, stored_hash):

                        # Both username and password are correct.
                        # Return True to indicate a successful login.
                        return True, "Welcome back!"

                    # The username was found, but the password was wrong.
                    # break stops the loop because we do not need
                    # to check any more usernames.
                    break

    # If the username is not found or the password is incorrect,
    # return the same error message.
    # This is done for security so someone cannot discover
    # whether a particular username is registered.
    return False, "Wrong username or password."


# FUNCTION 6: main()
# This is the main function that controls the whole program.
# It displays the menu and allows the user to choose an action.
def main():

    # while True creates a loop that keeps the menu running.
    # The menu only stops when the user chooses Exit.
    while True:

        # Display the three options available to the user.
        # \n creates a new line before displaying the menu.
        print("\n1. Register\n2. Log in\n3. Exit")

        # input() waits for the user to enter a choice.
        # The choice is stored in the variable called choice.
        choice = input("> ")

        # Check whether the user selected option 3.
        if choice == "3":

            # Display a goodbye message.
            print("Goodbye!")

            # break stops the while loop and exits the menu.
            break

        # Check whether the user selected option 1 or option 2.
        if choice in ("1", "2"):

            # Ask the user to enter their username.
            name = input("Username: ")

            # Ask the user to enter their password.
            password = input("Password: ")

            # If the user selects 1, call register_user().
            if choice == "1":

                # register_user() checks the details and creates
                # the account if all the conditions are satisfied.
                #
                # It returns two values:
                # ok = True or False
                # message = an explanation of the result.
                ok, message = register_user(name, password)

            # If the user selects 2, perform the login instead.
            else:

                # login_user() checks the username and password.
                ok, message = login_user(name, password)

            # Display the result.
            # If ok is True, print "OK:".
            # If ok is False, print "NO:".
            # The message explains what happened.
            print(("OK: " if ok else "NO: ") + message)


# This condition checks whether auth.py is being run directly.
# It prevents main() from automatically running if this file
# is imported into another Python file.
if __name__ == "__main__":

    # Start the program by calling the main() function.
    main()
