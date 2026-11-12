# Approach: Iterative Reversal + Three Pointers
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# n = number of nodes in the linked list
#
# Use three pointers to reverse the linked list:
# 1. prev: Points to the previous node in the reversed list.
# 2. curr: Points to the current node being processed.
# 3. next_node: Temporarily stores the next node.
#
# For each node:
# - Save the next node before changing any links.
# - Reverse the current node's next pointer.
# - Move prev and curr one step forward.
#
# After the loop, prev points to the new head
# of the reversed linked list.

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        # Initialize prev as None because the original
        # head will become the tail of the reversed list.
        prev = None

        # Start from the original head of the linked list.
        curr = head

        # Traverse the linked list until all nodes are processed.
        while curr:

            # Step 1: Save the next node before reversing the link.
            # This prevents losing access to the remaining nodes.
            next_node = curr.next

            # Step 2: Reverse the current node's next pointer.
            # Make the current node point to the previous node.
            curr.next = prev

            # Step 3: Move prev to the current node.
            # This node becomes the new head of the reversed part.
            prev = curr

            # Step 4: Move curr to the next unprocessed node.
            curr = next_node

        # When curr becomes None, all nodes have been reversed.
        # prev now points to the new head of the linked list.
        return prev