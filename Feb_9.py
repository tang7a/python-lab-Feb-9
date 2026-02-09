locker_stack = []

locker_stack.append("Math textbook")
locker_stack.append("Winter jacket")
locker_stack.append("Backpack")

print("Locker stack:", locker_stack)

removed_item = locker_stack.pop()
print("Removed item:", removed_item)

print("Updated locker stack:", locker_stack)

print("Current top item:", locker_stack[-1])