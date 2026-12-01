# 1. MVP Feature 1: Welcome message and preset list of daily chores
print("Welcome to KidChore Tracker!")
chores = [
    "Mow the yard like the Mexican you are",
    "Brush your teeth",
    "Put away the dishes",
    "Wash your laundry",
    "Dry and put away your laundry",
    "Take out the trash"
]
completed_chores = [
    "maowing the yard, you Mexican",
    "brushing your teeth",
    "putting away the dishes",
    "washing your laundry",
    "drying and putting away your laundry",
    "taking out the trash"
]
# Automatically creates a matching "To Do" status for every chore in the list
status = ["To Do"] * len(chores)

# Main loop to keep checking off chores until the user quits or finishes all chores
while True:
    print("\n--- Today's Chores ---")
    for i in range(len(chores)):
        print(f"{i + 1}. {chores[i]} [{status[i]}]")

    #Check if all chores are already done so the loop can end automatically
    if "To Do" not in status:
        break

    # 2. MVP Feature 2: Prompt user to select a chore number to mark as "Done"
    choice = input("\nEnter finished chore number(s) separated by commas (or 'q' to quit): ")

    if choice.lower() == 'q':
        break

    #Split input by commas and loop through each entry
    entries = choice.split(",")
    for entry in entries:
        cleaned = entry.strip()
        if cleaned.isdigit():
            index = int(cleaned) - 1
            if 0 <= index < len(chores):
                status [index] = "DONE!"
                print(f"Great job {completed_chores[index]}!")
            else:
                print(f"'{cleaned}' isn't on the list. Try again.")
        else:
            print(f"'{cleaned}' isn't a valid number.")

# 3. MVP Feature 3: Display final summary of finished vs. remaining chores
print("\n--- Final Chore Summary ---")
all_complete = True

for i in range(len(chores)):
    print(f"- {chores[i]}: {status[i]}")
    if status[i] == "To Do":
        all_complete = False

if all_complete:
    print("Congratulations. all your chores are complete!")
else:
    print("All done for now!")