# 752. Open the Lock

You are presented with a 4-wheel circular combination lock, where each wheel displays digits from `'0'` to `'9'` and wraps around between `'9'` and `'0'`. Starting from `'0000'`, each single move rotates one wheel by one position forward or backward. You are given a list of `deadends`—codes that permanently jam the lock if reached—and a `target` code. The goal is to determine the minimum number of moves required to reach `target` without hitting any dead end, or return `-1` if it cannot be done.

**Example 1:**
```
Input: deadends = ["0201","0101","0102","1212","2002"], target = "0202"
Output: 6
Explanation: A valid 6-step path is "0000" -> "1000" -> "1100" -> "1200" -> "1201" -> "1202" -> "0202". Reaching "0102" along another path would lock the wheels.
```

**Example 2:**
```
Input: deadends = ["8888"], target = "0009"
Output: 1
Explanation: Rotating the fourth wheel backward by one step moves directly from "0000" to "0009".
```

**Example 3:**
```
Input: deadends = ["8887","8889","8878","8898","8788","8988","7888","9888"], target = "8888"
Output: -1
Explanation: Every immediate neighbor of the target is a dead end, making it unreachable.
```

**Constraints:**
- `1 <= deadends.length <= 500`
- `deadends[i].length == 4`
- `target.length == 4`
- `target` is not included in `deadends`.
- Both `target` and each string in `deadends` contain digits only.