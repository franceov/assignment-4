# undo_redo_system.py
from node import Node

class Stack:
    def __init__(self):
        self.top = None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if not self.top:
            return None
        removed = self.top
        self.top = self.top.next
        return removed.value

    def peek(self):
        return self.top.value if self.top else None

    def print_stack(self):
        cur = self.top
        if not cur:
            print("Undo/Redo stack is empty")
            return
        while cur:
            print(f"- {cur.value}")
            cur = cur.next

def run_undo_redo():
    undo_stack = Stack()
    redo_stack = Stack()

    MENU = """--- Undo/Redo Manager ---
1. Perform action
2. Undo
3. Redo
4. View Undo Stack
5. View Redo Stack
6. Exit
Select an option: """

    while True:
        choice = input(MENU).strip()
        if choice == "1":
            action = input("Describe the action (e.g., Insert 'a'): ").strip()
            if action:
                undo_stack.push(action)
                redo_stack = Stack()  # nouvelle action => on efface le redo
                print(f"Action performed: {action}")
            else:
                print("No action provided.")
        elif choice == "2":
            val = undo_stack.pop()
            if val is None:
                print("No actions to undo")
            else:
                redo_stack.push(val)
                print(f"Undid action: {val}")
        elif choice == "3":
            val = redo_stack.pop()
            if val is None:
                print("No actions to redo")
            else:
                undo_stack.push(val)
                print(f"Redid action: {val}")
        elif choice == "4":
            print("Undo Stack:")
            undo_stack.print_stack()
        elif choice == "5":
            print("Redo Stack:")
            redo_stack.print_stack()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    run_undo_redo()
