class Node:
  def __init__(self, data):
    self.data = data #The cargo of our node
    self.next = None

# Create individual nodes
red = Node("Red")
blue = Node("Blue")
purple = Node("Purple")

# blue -> red -> purple
blue.next = red
red.next = purple

# print(red.data)
# print(blue.data)

# # starting from blue how can I print the color red
# print(blue.next.data)

# # starting from blue how can I print the purple red
# print(blue.next.next.data)


black = Node("Black")
green = Node("Green")

purple.next = green
green.next = black


# Traversing my Linked List
print("Traversing my Linked List")
current = red
while current:
  # print the data of the current node I'm looking at
  print(current.data)

  # Move the crown to the next node
  current = current.next