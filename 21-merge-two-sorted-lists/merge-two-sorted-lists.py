# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:

        arr = []

        while list1 is not None:
            arr.append(list1.val)
            list1 = list1.next
            
        
        while list2 is not None:
            arr.append(list2.val)
            list2 = list2.next

        arr.sort()

        head = ListNode()
        curr = head

        for x in arr:
            curr.next = ListNode(x)
            curr = curr.next
        
        return head.next



        