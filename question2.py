
# Question2
# You are given the heads of two sorted linked lists list1 and list2.
# Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.
# Return the head of the merged linked list.
# Example: Input: list1 = [1,2,4], list2 = [1,3,4]. Output: [1,1,2,3,4,4].


# define a node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1, list2):
    # Create the Dummy start node and a pointer
    dummy = ListNode()
    current = dummy
    
    # While there are still nodes in BOTH lists;
    while list1 is not None and list2 is not None:
        
        # Compare the numbers at the front of both lists
        if list1.val < list2.val:
            # List 1 has the smaller number. Attach it to our new list.
            current.next = list1
            # Move on to the next node in List 1
            list1 = list1.next
        else:
            # List 2 has the smaller number. Attach it to our new list.
            current.next = list2
            # Move on to the next node in List 2
            list2 = list2.next
            
        # Move our current finger forward so we are ready to attach the next node
        current = current.next
        
    # One of the lists is empty now. Attach whichever list still has nodes left to the end of our new list.
    if list1 is not None:
        current.next = list1
    elif list2 is not None:
        current.next = list2
        
    # Return the new list
    return dummy.next