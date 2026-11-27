def greet_user():

    full_name = input("Please enter your full name and seperate it with a space: ")
    space_index = full_name.find(" ")
    arr = full_name[0:space_index], full_name[space_index+1:]
    first_name = arr[0].capitalize()
    last_name = arr[1].capitalize()
    print("Hi ",first_name, last_name)
    
greet_user()