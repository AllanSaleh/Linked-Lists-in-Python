class Node:
  def __init__(self, data):
    self.data = data #The cargo of our node
    self.next = None #This links us to the next node in the chain

class LinkedList:
  def __init__(self):
    self.head = None #Keeps track of the beginning of the chain, if I know where the chain starts I can find anything in the chain
    self.tail = None
  
  def is_empty(self):
    return self.head is None
  
  # Adding nodes to the end of the list
  def append_without_tail(self, data):
    new_node = Node(data)

    if self.is_empty(): #Checking if the list is empty
      self.head = new_node #If list is empty set the new_node as the head of the list
      return #This will break me out of the function
    
    current = self.head # Start at the beginning of the chain
    while current.next: #Checking if there is a next node
      current = current.next #If there is, then I'll move over to the next node
    
    # Once the while loop finishes current should be a node, with nothing coming next (AKA the end)
    current.next = new_node

  # Adding nodes to the end of the list
  def append_with_tail(self, data):
    new_node = Node(data)

    if self.is_empty(): #Checking if the list is empty
      self.head = new_node #If list is empty set the new_node as the head of the list
      self.tail = new_node #If list is empty set the new_node as the tail of the list
      return #This will break me out of the function

    self.tail.next = new_node #The Tail links to the new node
    self.tail = new_node #We move the Tail moves to the new_node as its the last node now
  
  def traverse(self):
    print("============= List Contents ==================")
    if self.is_empty():
      return "Sorry list is empty"
    
    current = self.head
    while current:
      print(current.data)
      current = current.next
  
  def insert_at_position(self, position, data):
    '''adding a node at a position (starts from 1)'''
    new_node = Node(data)

    current = self.head #Starting from the front of the list

    counter = 1
    while counter < position: #Traversing down the list of the instances just in-front of the position we want to add
      current = current.next
      counter += 1

    new_node.next = current.next #New node points to the current.next node
    current.next = new_node


  def delete_at_position(self, position):
    current = self.head
    counter = 1

    # Move to the node just in front of the node we want to remove
    while counter < position:
      current = current.next
      counter += 1
      
    node_before_target_delete = current
    node_to_delete = current.next
    # Set the current nodes next to the node we want to remove's next
    if node_to_delete.next is None:
      node_before_target_delete.data = None
      return
    
    node_before_target_delete = node_to_delete.next








songs = LinkedList()
print(songs.is_empty())
songs.append_with_tail("Bad")
songs.append_with_tail("Beat it")
songs.append_with_tail("Changes")
songs.append_with_tail("Man in the Mirror")

# songs.insert_at_position(2,"Hanger 18")
# songs.insert_at_position(2,"Hanger 19")
# songs.insert_at_position(2,"Hanger 20")

songs.delete_at_position(1)


songs.traverse()