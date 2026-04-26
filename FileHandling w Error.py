try:
    
    username = input("Enter username: ")
    age = int(input("Enter age: "))  

    
    with open("users.txt", "a") as file:
     file.write(f"{username} - {age}\n")

    print("\nUser saved successfully!\n")

    
    print("Saved Users:")
    with open("users.txt", "r") as file:
        for line in file:
            print(line.strip())


except ValueError:
    print("Error: Age must be a number.")
except Exception as e:
    print("An unexpected error occurred:", e)


finally:
    print("\nSystem complete.")