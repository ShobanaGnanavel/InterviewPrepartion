class SinglyNode:
    def __init__(self,val,next=None):
        self.val =val
        self.next=next
    
    def __str__(self):
        return str(self.val)

# Traverse the list - O(n)
def traverse_list(Head):
    curr = Head
    while curr:
        print(curr)
        curr=curr.next

# Diplay linked list - O(n)
def display(Head):
    curr=Head
    elements=[]
    while curr:
        elements.append(str(curr.val))
        curr=curr.next
    print("->".join(elements))

# Search for node value - O(n)
def search(head,val):
    curr=head
    while curr:
        if curr.val == val:
            return True
        curr=curr.next
    return False

Head = SinglyNode(1)
A = SinglyNode(3)
B = SinglyNode(4)
C = SinglyNode(7)

Head.next = A
A.next = B
B.next = C

# print(Head)

traverse_list(Head)
display(Head)
print(search(Head,17))