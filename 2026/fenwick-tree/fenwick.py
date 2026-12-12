
from typing import List

class BinaryIndexedTree:
    """
    A Binary Indexed Tree (BIT) / Fenwick Tree implementation for 
    efficient prefix sum queries and point updates in O(log N) time.
    """
    def __init__(self, size: int):
        # 1-indexed array initialization to handle tree properties
        self.tree = [0] * (size + 1)
        
    def update(self, i: int, delta: int) -> None:
        """
        Adds a delta value to the frequency of the element at index i.
        Propagates the change up through the responsible nodes.
        """
        while i < len(self.tree):
            self.tree[i] += delta
            i += i & (-i)  # Move to the next overlapping range via LSB addition
            
    def query(self, i: int) -> int:
        """
        Computes the prefix sum from index 1 to i.
        Aggregates the counts of all smaller elements encountered so far.
        """
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & (-i)  # Move to the parent range via LSB subtraction
        return total


class Solution:
    def countSmaller(self, nums: List[int]) -> List[int]:
        """
        Counts the number of smaller elements to the right of each element in nums.
        
        Args:
            nums (List[int]): List of input integer elements.
            
        Returns:
            List[int]: Count of smaller elements after self for each positions.
        """
        if not nums:
            return []
            
        # Step 1: Coordinate Compression
        # Maps unique values to a 1-indexed continuous range to optimize space in the BIT.
        unique_sorted = sorted(set(nums))
        ranks = {val: i + 1 for i, val in enumerate(unique_sorted)}
        
        bit = BinaryIndexedTree(len(unique_sorted))
        result = []
        
        # Step 2: Backward pass (Right to Left)
        # Processing from the end guarantees that the BIT only contains elements to the right.
        for num in reversed(nums):
            rank = ranks[num]
            
            # Query the tree for elements with a strictly lower rank
            smaller_count = bit.query(rank - 1)
            result.append(smaller_count)
            
            # Record the occurrence of the current number's rank in the BIT
            bit.update(rank, 1)
            
        # Step 3: Restore the original relative order by reversing the result
        return result[::-1]


# =============================================================================
# Automated Test Cases & Execution Block
# =============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("Running Verification Suite for Count of Smaller Numbers After Self")
    print("=" * 60)
    
    solver = Solution()
    
    # Test Scenarios mapping edge cases, negatives, and normal conditions
    test_cases = [
        {"input": [5, 2, 6, 1], "expected": [2, 1, 1, 0], "desc": "Standard Mixed Array"},
        {"input": [-1, -1], "expected": [0, 0], "desc": "Duplicate Negative Values"},
        {"input": [1, 2, 3, 4], "expected": [0, 0, 0, 0], "desc": "Strictly Increasing Sequence"},
        {"input": [4, 3, 2, 1], "expected": [3, 2, 1, 0], "desc": "Strictly Decreasing Sequence"},
        {"input": [2, 0, 1], "expected": [2, 0, 0], "desc": "Array with Zero Element"},
        {"input": [], "expected": [], "desc": "Empty Input Boundary Condition"}
    ]
    
    passed_all = True
    for idx, case in enumerate(test_cases, 1):
        actual = solver.countSmaller(case["input"])
        status = "PASSED ✅" if actual == case["expected"] else "FAILED ❌"
        
        print(f"Test {idx} [{case['desc']}]:")
        print(f"  Input:    {case['input']}")
        print(f"  Expected: {case['expected']}")
        print(f"  Actual:   {actual}")
        print(f"  Status:   {status}\n")
        
        if actual != case["expected"]:
            passed_all = False
            
    print("=" * 60)
    if passed_all:
        print("🎉 SUCCESS: All test cases passed! Ready for production deployment.")
    else:
        print("🚨 FAILURE: One or more test cases did not pass verification.")
    print("=" * 60)
