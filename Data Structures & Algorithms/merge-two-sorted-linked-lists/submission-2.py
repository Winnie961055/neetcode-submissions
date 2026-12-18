# Approach: Dummy Node + Two Pointers
# Time Complexity: O(m + n)
# Space Complexity: O(1)
#
# m = number of nodes in list1
# n = number of nodes in list2
#
# Both linked lists are already sorted.
# Use two pointers to compare the current nodes.
# Always connect the smaller node to the merged list.
#
# Use a dummy node to simplify the merging process.
# The tail pointer tracks the last node in the merged list.
#
# When one list becomes empty, connect the remaining
# nodes from the other list directly.
#
# Return dummy.next because dummy itself is not
# part of the final merged list.

class Solution:
    def mergeTwoLists(
        self,
        list1: Optional[ListNode],
        list2: Optional[ListNode]
    ) -> Optional[ListNode]:

        # Create a dummy node to simplify merging.
        dummy = ListNode(0)

        # Tail points to the last node of the merged list.
        # Initially, both dummy and tail point to the same node.
        tail = dummy

        # Continue while both lists still have nodes.
        while list1 and list2:

            # Choose the smaller node from list1.
            if list1.val <= list2.val:

                # Connect the current list1 node to the merged list.
                tail.next = list1

                # Move list1 to its next unprocessed node.
                list1 = list1.next

            else:
                # Connect the current list2 node to the merged list.
                tail.next = list2

                # Move list2 to its next unprocessed node.
                list2 = list2.next

            # Move tail to the node we just added.
            tail = tail.next

        # At least one list is now empty.
        # Connect the remaining nodes without further comparisons.
        if list1:
            tail.next = list1
        else:
            tail.next = list2

        # Skip the dummy node and return the actual merged head.
        return dummy.next
        
        
