# Single Number

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python3 |
| **Solved On** | December 30, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/single-number/) |
| **Runtime** | 0 ms |
| **Memory** | 20.9 MB |

## Approach

use bit manipulation and properties of xor to cancel out the duplicates 

## Problem Description

<p>Given a <strong>non-empty</strong>&nbsp;array of integers <code>nums</code>, every element appears <em>twice</em> except for one. Find that single one.</p>

<p>You must&nbsp;implement a solution with a linear runtime complexity and use&nbsp;only constant&nbsp;extra space.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [2,2,1]</span></p>

<p><strong>Output:</strong> <span class="example-io">1</span></p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [4,1,2,1,2]</span></p>

<p><strong>Output:</strong> <span class="example-io">4</span></p>
</div>

<p><strong class="example">Example 3:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [1]</span></p>

<p><strong>Output:</strong> <span class="example-io">1</span></p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 3 * 10<sup>4</sup></code></li>
	<li><code>-3 * 10<sup>4</sup> &lt;= nums[i] &lt;= 3 * 10<sup>4</sup></code></li>
	<li>Each element in the array appears twice except for one element which appears only once.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: Think it through || Time: O(n) Space: O(1) || Python Go Explained
**Author**: [@satyamsinha93](https://leetcode.com/satyamsinha93/)
**Upvotes**: 807 👍
**Link**: [View Original Post](https://leetcode.com/problems/single-number/solutions/1771771/)

---


### Edge Cases:
1. No element appears twice; it is a constraint so not possible
2. Single length array; return the only element already present in the array
3. len(nums) > 1; find the single element that does not appear twice

### Approaches:
1. **Brute Force**
Intuition:
Iterate through every element in the nums and check if any of the element does not appear twice, in that case return the element.
*Time: O(n^2)
Space: O(1)*

2. **Use Sorting**
Intuition:
If the elements of the nums array are sorted/when we sort it, we can compare the neighbours to find the single element. It is already mentioned that all other elements appear twice except one.
*Time: O(nlogn) for sorting then O(n) to check neighbouring elements
Space: O(1)*

3. **Use Hashing/Set**
Intuition:
i) As we iterate through the nums array we store the elements encountered and check if we find them again while iteration continues. While checking if we find them again, we maintain a single_element object/variable which stores that single element, eventually returning the single_element.
ii) The other way is to maintain a num_frequency hashmap/dictionary and iterate over it to find which has exactly 1 frequency and return that key/num.
*Time: O(n) for iterating over the nums array
Space: O(n) for hashing*

4. **Use Xor/Bit Manipulation**
Intuition:
Xor of any two num gives the difference of bit as 1 and same bit as 0.
Thus, using this we get 1 ^ 1 == 0 because the same numbers have same bits.
So, we will always get the single element because all the same ones will evaluate to 0 and 0^single_number = single_number.
*Time: O(n)
Space: O(1)*

```
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        xor = 0
        for num in nums:
            xor ^= num
        
        return xor

```

In Golang:

```
func singleNumber(nums []int) int {
    result := 0
    for _, num := range nums{
        result ^= num
    }

    return result
}
```

**Updated**:
*You can find more of my solutions like this in discuss forums by searching through either **satyamsinha93** or **Think it through**.*

Thanks for all the love and upvoting!

</details>
