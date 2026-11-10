# Approach: Hash Map + Binary Search
# set() Time Complexity: O(1)
# get() Time Complexity: O(log n)
# Space Complexity: O(N)
#
# N = total number of stored records
# n = number of records for the queried key
#
# Store each key's history as a list of
# (timestamp, value) tuples.
#
# Since timestamps are strictly increasing,
# use Binary Search to find the latest timestamp
# that is less than or equal to the query timestamp.

class TimeMap:

    def __init__(self):
        # Initialize a dictionary to store key histories.
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:

        # Create an empty list if the key does not exist.
        if key not in self.data:
            self.data[key] = []

        # Append the timestamp and value as a tuple.
        self.data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        # Return an empty string if the key does not exist.
        if key not in self.data:
            return ""

        # Initialize the search boundaries.
        left = 0
        right = len(self.data[key]) - 1

        # Store the latest valid value.
        answer = ""

        # Continue searching while the range is valid.
        while left <= right:

            # Calculate the middle index.
            mid = (left + right) // 2

            # If the timestamp is greater than the target,
            # search the left half.
            if self.data[key][mid][0] > timestamp:
                right = mid - 1

            # If the timestamp is less than or equal to the target,
            # record the value and search for a newer valid timestamp.
            else:
                answer = self.data[key][mid][1]
                left = mid + 1

        # Return the latest valid value.
        return answer

