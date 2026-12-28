# Largest Number At Least Twice of Others

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python3 |
| **Solved On** | December 28, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/largest-number-at-least-twice-of-others/) |
| **Runtime** | 0 ms |
| **Memory** | 19 MB |

## Approach

max(nums)   to find maximum
nums.index(maximum)   for index of the  maximum

## Problem Description

<p>You are given an integer array <code>nums</code> where the largest integer is <strong>unique</strong>.</p>

<p>Determine whether the largest element in the array is <strong>at least twice</strong> as much as every other number in the array. If it is, return <em>the <strong>index</strong> of the largest element, or return </em><code>-1</code><em> otherwise</em>.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> nums = [3,6,1,0]
<strong>Output:</strong> 1
<strong>Explanation:</strong> 6 is the largest integer.
For every other number in the array x, 6 is at least twice as big as x.
The index of value 6 is 1, so we return 1.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> nums = [1,2,3,4]
<strong>Output:</strong> -1
<strong>Explanation:</strong> 4 is less than twice the value of 3, so we return -1.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>2 &lt;= nums.length &lt;= 50</code></li>
	<li><code>0 &lt;= nums[i] &lt;= 100</code></li>
	<li>The largest element in <code>nums</code> is unique.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: Python Elegant & Short | O(n) time one pass | O(1) space | 98.3% faster | 99.7% memory
**Author**: [@Kyrylo-Ktl](https://leetcode.com/Kyrylo-Ktl/)
**Upvotes**: 31 👍
**Link**: [View Original Post](https://leetcode.com/problems/largest-number-at-least-twice-of-others/solutions/2383331/)

---

![image](https://assets.leetcode.com/users/images/c25ff72b-bf86-419e-ac31-2346da697e7d_1659708965.3972194.png)

```
def dominantIndex(self, nums: List[int]) -> int:
	first_max = second_max = -1
	max_ind = 0

	for i, num in enumerate(nums):
		if num >= first_max:
			first_max, second_max = num, first_max
			max_ind = i
		elif num > second_max:
			second_max = num

	if first_max < 2*second_max:
		max_ind = -1

	return max_ind
```

If you like this solution remember to **upvote it** to let me know.



</details>
