from node import Node

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, value):
        new_node = Node(value)
        if not self.front:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if not self.front:
            return None
        removed = self.front
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return removed.value

    def peek(self):
        return self.front.value if self.front else None

    def print_queue(self):
        cur = self.front
        if not cur:
            print("Queue is empty")
            return
        while cur:
            print(f"- {cur.value}")
            cur = cur.next

def run_help_desk():
    queue = Queue()
    MENU = """--- Help Desk Ticketing System ---
1. Add customer
2. Help next customer
3. View next customer
4. View all waiting customers
5. Exit
Select an option: """
    while True:
        choice = input(MENU).strip()
        if choice == "1":
            name = input("Enter customer name: ").strip()
            if name:
                queue.enqueue(name)
                print(f"{name} added to the queue.")
            else:
                print("No name provided.")
        elif choice == "2":
            served = queue.dequeue()
            if served is None:
                print("No customers to help.")
            else:
                print(f"Helped: {served}")
        elif choice == "3":
            nxt = queue.peek()
            if nxt is None:
                print("No customers waiting.")
            else:
                print(f"Next customer: {nxt}")
        elif choice == "4":
            print("Waiting customers:")
            queue.print_queue()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-5.")

if __name__ == "__main__":
    run_help_desk()
