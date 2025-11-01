from datetime import datetime

print("\nWelcome to your daily tasks planner!\n")

current_time = datetime.now()
name = input("Enter your name: ")
print(f"Hello {name}! Let's plan your day")
print("type finish to exist the program, when its prompt for task")

task_dict = dict()

"""Now we create a loop and prompt the user to keep entering their tasks and time limit
and store the results on the task_dict dictionary"""

daily_task = ""
while daily_task != "finish":
    daily_task = input("Enter your task: ")
    if daily_task == "finish":
        break
    time_limit = input("Could you please tell how many minutes will this task take?")
    time_limit += " minutes"
    # print(f"Task: {daily_task}, total time = {time_limit}")
    task_dict[daily_task] = time_limit

"""Now we calculate total minutes,
we can do this by  getting each value from the dict, storing it in the
list and printing total value using the sum"""

total_minutes = list()

for minutes in task_dict.values():
    split_digits = minutes.split()
    total_minutes.append(int(split_digits[0]))

print(f"\nTotal minutes for your today's tasks should be {sum(total_minutes)} minutes\n")
print("Thank you for using the App!")
