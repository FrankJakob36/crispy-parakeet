# Create a Node class to represent each customer in the waitlist
class Node:
    
    def __init__(self, name): #This will be used with the linked list.
     self.name = name # Customer's name  
     self.next = None #Point the next node
     
     
    
    
    
    '''
    A class representing a node in a linked list.
    Attributes:
        name (str): The name of the customer.
        next (Node): A reference to the next node in the list.
    '''

class LinkedList:
    def __init__(self):
        self.head = None # Initialize the head of the list to None  
    
def add_front(self, name):
    new_node = Node(name) # Create a new node with the given name
    new_node.next = self.head # Point the new node to the current head
    self.head = new_node # Update the head to be the new node
    
def add_end(self, name):
    """Adds a customer to the end of the waitlist."""
    new_node= Node(name) # Create a new node with the given name
    if self.head is None:
        self.head = new_node
        return
    
    current_node=self.head
    while current_node.next:
        current_node=current_node.next
    current_node.next=new_node
    
def remove(self, name):
    """Removes a customer from the waitlist by name."""
    current_node=self.head
    
    #Remove from head
    if current_node and current_node.name==name:
        self.head=current_node.next
        current_node=None
        return
    
    
    #Find and remove node
    previous_node=None
    while current_node and current_node.name!=name:
        previous_node=current_node
        current_node=current_node.next
        
    #If the name was not found
    if current_node is None:
        print(f"Customer {name} not found in the waitlist.")
        return
    
    #Unlink the node
    previous_node.next=current_node.next
    current_node=None
    
    
def print_list(self):
    """Prints the current waitlist."""
    current_node=self.head
    if current_node is None:
        print("The waitlist is empty.")
        return
    
    while current_node:
        print(current_node.name)
        current_node=current_node.next



# Create a LinkedList class to manage the waitlist

    '''
    A class representing a linked list to manage a waitlist.
    Attributes:
        head (Node): The first node in the linked list.
    Methods:
        add_front(name): Adds a customer to the front of the waitlist.
        add_end(name): Adds a customer to the end of the waitlist.
        remove(name): Removes a customer from the waitlist by name.
        print_list(): Prints the current waitlist.
    '''
    


def waitlist_generator():
    
    waitlist= LinkedList()
    # Create a new linked list instance
    
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            # Call the add_front method
            add_front(waitlist, name)

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            # Call the add_end method
            add_end(waitlist, name)

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            # Call the remove method
            remove(waitlist, name)
            
            
        elif choice == "4":
            print("Current waitlist:")
            # Print out the entire linked list using the print_list method.
            print_list(waitlist)
            
            

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")

# Call the waitlist_generator function to start the program
waitlist_generator()

'''
Design Memo: Write Your Design Memo Include a 200–300 word response in your code or in a .txt file:
- How does your list work?
- What role does the head play?
- When might a real engineer need a custom list like this?
'''
#The list works by using Nodes to hold customers names and pointers called next pointers to lead to the next node in the sequence. These nodes are useful because they can be managed by what is called the LinkedList. Adding and Removing the customers updates the pointers instead of changing a chunk of data. This makes them run faster and requires less resources allocated to running this specific program. The list runs by traveling down from the head node, allowing you to access or modify the elements.
#The head plays a crucial role by being the starting point of the linked list. It is not just the first node but instead allows access to the entire list of customers. If there is no head the list will be considered empty and you wont be able to access any of the nodes. The head works as a reference point as well so that the code knows where to place another name on the list. It creates a chain of nodes that can be accessed in order. 
#A real engineer might need a custom list that is similar to this when they are working with a system that requires dynamic memory allocation and multiple back to back insertions and deletions. For example if designing a music player for a company. The music player may require functions to rapidly add and remove songs from a queue, or from liked songs, or a playlist. Using a linked list here would allow for more efficiency than arrays or other data structures which require more RAM and time to run. Another example of this could be browsing history if you are working on a project for a web browser company.