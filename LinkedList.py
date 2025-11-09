class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.n = 0

    def __len__(self):
        return self.n

    # inserting the new node in the starting of the linked list
    def insert_head(self, value):
        # new node creation
        new_node = Node(value)

        # create connnection
        new_node.next = self.head

        # reassign head
        self.head = new_node

        # increment n
        self.n = self.n + 1

    # to insert at the tail
    # first traverse to the last node of the list
    # but this will not work for empty list
    def append(self, value):
        new_node = Node(value)

        if self.head == None:
            self.head = new_node
            self.n = self.n + 1
            return

        curr = self.head
        while curr.next != None:
            curr = curr.next

        # you are at the last Node
        curr.next = new_node
        self.n = self.n + 1

        # inserting at the after some node

    def insert_after(self, after, value):
        new_node = Node(value)

        curr = self.head

        while curr != None:
            if curr.data == after:
                break
            curr = curr.next
        # jaba current sanga after data match hunca tesbela break hunxa ani curr ma tyo  naya value basxa

        # case 1 brak-1 item mil gaya --->curr->not none
        if curr != None:
            # logic--new node ko next ma curr ko next lai store garne
            new_node.next = curr.next
            # curr ko next chai new node hunxa
            curr.next = new_node
            self.n = self.n + 1
            print(f"Inserted {value} after {after}")
        else:
            # ie. last samma search garyo vetiena
            print("Item not found")

        # case 2 loop pura chala ->item nai mila ->curr->None

    # another traversing tech for direct printing
    def __str__(self):
        curr = self.head
        result = ""

        while curr != None:
            result = result + str(curr.data) + "->"
            curr = curr.next
        return result[:-2]

    def traverse(self):

        # current store the head node
        # so that we can access the next address and data of the head
        current = self.head

        while current != None:
            print(current.data)
            # next node address
            current = current.next

    def clear(self):
        self.head = None
        self.n = 0

    def delete_head(self):
        if self.head == None:
            print("no data to delete")
            return

        self.head = self.head.next
        self.n = self.n - 1

    def pop(self):

        # for eg : we have 2->3->4->5->NOne 
        #here we need to delete 5 so we should break the link form 4 so that should loop until 4 ie. curr.next.next !=None

        curr = self.head

        #  case 1: for empty list
        if self.head is None:
            return "empty"

            # Case 2: Only one element
        if curr.next is None:
            # so delete head
            self.head = None
            self.n -= 1
            return

        while curr.next.next is not None:
            curr = curr.next

        # curr is the second last node
        curr.next = None
        self.n = self.n - 1


L = LinkedList()
print(L.head)


print("length at starting ", len(L))


# L.insert_head(1)
# L.insert_head(2)
# L.insert_head(3)
# L.insert_head(4)
# yeha first ma 4 hunxa then 3 then 2 and 1

L.append(0)
L.append(4)

print("length")
print(len(L))
print("traverse")
L.traverse()
print("printing linked list")
print(L)

L.append(6)
print(L)

L.insert_after(4, 600)
print(L)


L.insert_after(7, 600)
# print("clearing")
# L.clear()
# print("printing linked list ")
# print(L)

# L.delete_head()
# print(L)

# L.delete_head()
# print(L)

# L.delete_head()
# print(L)

# L.delete_head()
# print(L)

# L.delete_head()
# print(L)

L.pop()
print(L)

L.pop()
print(L)

L.pop()
print(L)

L.pop()
print(L)
