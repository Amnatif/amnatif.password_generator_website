import string 
import random
from flask import Flask, render_template, request

######################################################################

app = Flask(__name__)

# function to generate a password of a given size with optional inclusion of digits and special characters
def generate_password(size, num_flag = True, special_flag = True):
    option = LETTERS
    option += DIGITS if num_flag else ''
    option += SPECIAL if special_flag else ''
    
    password = ''.join(random.choices(option, k=size))
    
    return password

    
#################################################################################

# constants 
LETTERS = string.ascii_letters
DIGITS = string.digits
SPECIAL = "!#$%&*+-.:;?@^_="

# size, num_flag, special_flag = get_user_input()
# password = generate_password(size, num_flag, special_flag)
# print(f"Your generated password is: {password}")
        

##################################################################################
 

@app.route("/", methods=["GET"])
def home():
    return render_template(
        "intro.html"
    )  

@app.route("/main", methods=["GET", "POST"])
def main():

    password = None

    if request.method == "POST":

        size = int(request.form["size"])

        num_flag = "digits" in request.form
        special_flag = "special" in request.form

        password = generate_password(
            size,
            num_flag,
            special_flag
        )

    return render_template(
        "index.html",
        password=password
    )
     


if __name__ == "__main__":
    app.run(debug=True)


# # function to ask the user for length and options for the password
# def get_user_input():
#     # print("The password length must be between 8 and 20 characters.")
#     # asking for length of the password 
#     while True:
#         try:
#             size = int(input("Please enter the length of the password desired within the given range: "))

#             if 8 <= size <= 20: # better as range is more obvious 
#                 break # exits the while loop if the input is valid
            
#             # print("ERROR: Password length must be between 8 and 20 characters.")
            
#         except ValueError:
#             # print("ERROR: Please enter a valid integer.")
#             pass
        
    
#     # asking for inclusion of digits
#     while True:
#         try:
#             # num_flag = input("Do you want to include digits in the password? (yes/no): ").lower()
#             if num_flag in ['yes', 'no']:
#                 num_flag = True if num_flag == 'yes' else False
#                 break
#         except ValueError:
#             # print("ERROR: Please enter 'yes' or 'no'.")
#             pass
    
#     # asking for inclusion of special characters
#     while True:
#         try:
#             # special_flag = input("Do you want to include special characters in the password? (yes/no): ").lower()
#             if special_flag in ['yes', 'no']:
#                 special_flag = True if special_flag == 'yes' else False
#                 break
#         except ValueError:
#             # print("ERROR: Please enter 'yes' or 'no'.")
#             pass
    
#     return size, num_flag, special_flag