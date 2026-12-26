import string     #module
import random     #module

uppercase = string.ascii_uppercase   #stores all captial letters ,attributes of the string module
lowercase = string.ascii_lowercase   #stores all small letters
numbers = string.digits              #stores all digits
symbols = string.punctuation         #provides punctual characters @!

print('\n============Password Generator================')

while True:
    try:
        length = int(input("Enter password length: "))

        if length <= 0:
            print("Please enter a positive number.")
            continue

    except ValueError:
        print("Invalid input! Please enter numbers only.")
        continue
    # Your password generation logic goes here
    all_characters = uppercase + lowercase + numbers + symbols

    password = []
    character_groups = [uppercase, lowercase, numbers, symbols]
    selected_groups = random.sample(character_groups, min(length, 4))

    for group in selected_groups:
        password.append(random.choice(group))

    while len(password) < length:
         password.append(random.choice(all_characters))

    random.shuffle(password)

    generated_password = ''.join(password)

    print("Generated Password:", generated_password)
    print('---------------------------')

    choice = input("Generate another password? (yes/no): ")

    if choice.lower() != "yes":
        break
    
   

