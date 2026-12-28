# Third Maximum Number

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python3 |
| **Solved On** | December 28, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/third-maximum-number/) |
| **Runtime** | 0 ms |
| **Memory** | 20.6 MB |

## Approach

sorted return a list so use
unique=sorted(set(nums),reverse=True)
to get list of sorted unique elements in O(n)

## Problem Description

<p>You are given an integer array <code>nums</code>.</p>

<p>Return the <strong>third distinct maximum</strong> number in this array. If the third <strong>maximum</strong> does not exist, return the <strong>maximum</strong> number.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> nums = [3,2,1]
<strong>Output:</strong> 1
<strong>Explanation:</strong>
The first distinct maximum is 3.
The second distinct maximum is 2.
The third distinct maximum is 1.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> nums = [1,2]
<strong>Output:</strong> 2
<strong>Explanation:</strong>
The first distinct maximum is 2.
The second distinct maximum is 1.
The third distinct maximum does not exist, so the maximum (2) is returned instead.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre><strong>Input:</strong> nums = [2,2,3,1]
<strong>Output:</strong> 1
<strong>Explanation:</strong>
The first distinct maximum is 3.
The second distinct maximum is 2 (both 2's are counted together since they have the same value).
The third distinct maximum is 1.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>4</sup></code></li>
	<li><code>-2<sup>31</sup> &lt;= nums[i] &lt;= 2<sup>31</sup> - 1</code></li>
</ul>

<p>&nbsp;</p>
<strong>Follow up:</strong> Can you find an <code>O(n)</code> solution?

##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: ✅ Python || 🔥Multiple Approaches🔥 || Comparison and Summary || Look at once  🔥🔥🔥
**Author**: [@Kashyap_Gohil](https://leetcode.com/Kashyap_Gohil/)
**Upvotes**: 37 👍
**Link**: [View Original Post](https://leetcode.com/problems/third-maximum-number/solutions/4967441/)

---

# Comparison of Three Approaches 
Approach	| Description	| Time Complexity | 	Space Complexity	| Comments
------------|---------------|-----------------|-------------------------|----------
| 1. Sorting and Indexing	| Sorts the unique elements and returns the third element from the end.	| **O(n log n)** (due to sorting)	| **O(n)** (potentially for creating a new set)	| Simplest approach conceptually.|
| 2. Set Operations	| Creates a set to remove duplicates, removes the two largest elements, and returns the maximum remaining element.	| **O(n)** (worst-case for set creation and finding max)	| **O(n)** (potentially for creating a new set)	| Avoids full sorting but might be less space-efficient.|
| 3. Maintaining Three Variables (Method 1 & 2)	| Iterates through the list and keeps track of the three largest unique elements encountered so far. | **O(n)** (single loop)	| **O(1)** | (uses constant extra space)	| Most space-efficient approach.Method 1 and 2 have slightly different implementations but similar complexity.|

# \uD83D\uDD3C IF YOU FIND THIS POST HELPFUL PLEASE UPVOTE \uD83D\uDC4D
# Approch 1:  Sorting and Indexing
```
class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        if len(set(nums)) >= 3:
            return sorted(set(nums))[-3]
        else:
            return sorted(set(nums))[-1]
```

# Approch 2: Set Operations
```
class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        nums = set(nums)
        if len(nums) < 3:
            return max(nums)
        else:
            nums.remove(max(nums))
            nums.remove(max(nums))
            return max(nums)
```
# Approch 3: Maintaining Three Variables (Method 1 & 2)
## Method 1 
```
class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        n = len(nums)
        result = 0

        Max = max(nums)
        secondMax = min(nums)
        thirdMax = float("-inf")

        for i in range(n):
            if nums[i] < Max and nums[i]  > secondMax:
                thirdMax = secondMax
                secondMax = nums[i]
            elif nums[i] < secondMax and nums[i] > thirdMax:
                thirdMax = nums[i]
            else:
                pass

        if len(set(nums)) >= 3:
            result = thirdMax
        else:
            result = Max
        return result


```
## Method 2 
```
class Solution:
    def thirdMax(self, nums: List[int]) -> int:
        first, second, third = float(\'-inf\'), float(\'-inf\'), float(\'-inf\')

        for num in nums:
            if num > first:
                first, second, third = num, first, second
            elif first > num > second:
                second, third = num, second
            elif second > num > third:
                third = num

        if third != float(\'-inf\'):
            return third
        else:
            return first
```
### \uD83D\uDD3C If you found my solution and information helpful, I would greatly appreciate your upvote, as it would motivate me to continue sharing more solutions. \uD83D\uDD3C
![upvote.jpg](https://assets.leetcode.com/users/images/a13ab0b5-6f2b-4804-87d2-999b78e64297_1712149472.8021562.jpeg)





</details>
