import os

def shutdown():
    confirm = input("Do you want to shut down the computer? (yes/no): ")

    if confirm.lower() == "yes":
        os.system("shutdown /s /t 1")   # For Windows
    else:
        print("Shutdown cancelled.")

# Call the function
shutdown()