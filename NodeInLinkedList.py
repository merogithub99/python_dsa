class Node:
  def __init__(self,value):
    self.data=value
    self.next=None

a=Node(1)
b=Node(2)
c=Node(3)

print(a.data)
print(b.data)
print(c.data)


# these are the addresses for the next node 
a.next=id(b)
b.next=id(c)

print(a.next)
print(b.next)
print(c.next)
