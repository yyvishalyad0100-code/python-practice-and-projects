# Validate user input Exercise
# 1. username no more 12 characters
# 2. username must not contain space
# 3. userame must not contain digits

username = input("Enter a username: ")


if len(username) > 12:
    print("Username can't contain more than 12 characters")
elif not username.find(" ") == -1:
    print("Username can't contain any space.")
elif not username.isalpha() == True:
    print("Username can't contain any digit.")
else:
    print(f'Welcome {username}')


