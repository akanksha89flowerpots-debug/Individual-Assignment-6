def step_tracker():
# Function
def set_steps_goal():
# input steps
goal = int(input("Enter your daily steps goal: "))
return goal
# Function to record daily steps for 7 days
def record_daily_steps():
# Initialize
total_steps = 0
# Loop for 7 days
for day in range(1, 8):
steps = int(input(f"Enter steps for day {day}: "))
# Add steps to total
total_steps = total_steps + steps
return total_steps
# Function to evaluate weekly performance
def weekly_performance(total_steps, goal):
# Calculate average steps
average = total_steps / 7
# Print
print(f"Average daily steps: {average:.2f}")
# Check performance
if average > goal:
print(f"You exceeded your goal of {goal} steps.")
elif average == goal:
print(f"You met your goal of {goal} steps.")
else:
print(f"You did not meet your goal of {goal} steps.")
# function to get goal
goal = set_steps_goal()
total_steps = record_daily_steps()
# function to evaluate performance
weekly_performance(total_steps, goal)
step_tracker()
