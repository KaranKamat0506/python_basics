# Python Interview Problem: Find the First Unique Character in a String

## 1. Problem statement

Given a string, find the **first character that appears exactly once**.

Example:

``` python
a = "programming"
```

Expected output:

``` text
p
```

A character is *unique* or *non-repeating* when its frequency is exactly
`1`. We need the **first** such character in the original string.

------------------------------------------------------------------------

## 2. Understand the approach before coding

Break the problem into three steps:

1.  Count how many times each character occurs.
2.  Store those counts in a dictionary.
3.  Traverse the original string again and print the first character
    whose frequency is `1`.

A dictionary is useful because it stores key-value pairs:

-   Key: character
-   Value: frequency of that character

For example, the frequency dictionary for `"programming"` is:

``` python
{
    'p': 1,
    'r': 2,
    'o': 1,
    'g': 2,
    'a': 1,
    'm': 2,
    'i': 1,
    'n': 1
}
```

## 3. Step 1 --- Create an empty dictionary

``` python
a = "programming"

freq = {}
```

Initially, `freq` is empty. We will fill it while iterating through the
string.

## 4. Step 2 --- Count each character

``` python
for char in a:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1
```

Understand the two conditions:

### If the character already exists

``` python
if char in freq:
    freq[char] += 1
```

The character has appeared before, so increase its count by one.

### If the character does not exist

``` python
else:
    freq[char] = 1
```

This is the first time we have encountered the character, so add it to
the dictionary with a count of `1`.

### Dry run for `"programming"`

  Character being processed   What happens                Frequency so far
  --------------------------- --------------------------- ------------------
  `p`                         New character               `p: 1`
  `r`                         New character               `r: 1`
  `o`                         New character               `o: 1`
  `g`                         New character               `g: 1`
  `r`                         Already exists; increment   `r: 2`
  `a`                         New character               `a: 1`
  `m`                         New character               `m: 1`
  `m`                         Already exists; increment   `m: 2`
  `i`                         New character               `i: 1`
  `n`                         New character               `n: 1`
  `g`                         Already exists; increment   `g: 2`

At the end:

``` python
freq = {
    'p': 1,
    'r': 2,
    'o': 1,
    'g': 2,
    'a': 1,
    'm': 2,
    'i': 1,
    'n': 1
}
```

The first loop only counts the characters. It does **not** decide which
unique character comes first.

------------------------------------------------------------------------

## 5. Step 3 --- Find the first unique character

Now traverse the original string again:

``` python
for char in a:
    if freq[char] == 1:
        print(char)
        break
```

Why do we loop over the original string instead of the dictionary?

Because the original string gives us the character order. We need the
**first** unique character, not just any character whose count is one.

The condition:

``` python
if freq[char] == 1:
```

checks whether the current character occurs exactly once.

When the condition is true:

``` python
print(char)
break
```

-   `print(char)` displays the character.
-   `break` immediately stops the loop because we have found the first
    unique character.

For `"programming"`, the second loop checks:

  Iteration   Character     Frequency `freq[char] == 1`?
  ----------- ----------- ----------- -----------------------------
  1           `p`                   1 True --- print `p` and stop

Output:

``` text
p
```

The loop does not need to check the remaining characters.

------------------------------------------------------------------------

## 6. Complete solution

``` python
a = "programming"

# Step 1: Count the frequency of each character
freq = {}

for char in a:
    if char in freq:
        freq[char] += 1
    else:
        freq[char] = 1

# Step 2: Find the first character with frequency 1
for char in a:
    if freq[char] == 1:
        print(char)
        break
```

Output:

``` text
p
```

## 7. Another dry run: `"level"`

Consider:

``` python
a = "level"
```

After the first loop, the dictionary is:

``` python
freq = {
    'l': 2,
    'e': 2,
    'v': 1
}
```

The second loop checks the original string from left to right:

  Iteration   Character     Frequency Result
  ----------- ----------- ----------- ---------------------------------------
  1           `l`                   2 Condition is False; continue
  2           `e`                   2 Condition is False; continue
  3           `v`                   1 Condition is True; print `v` and stop

Output:

``` text
v
```

The remaining `e` and `l` are not checked because `break` terminates the
loop.

### Important variable-name correction

Use the same loop variable consistently:

``` python
for char in a:
    if freq[char] == 1:
        print(char)
        break
```

In this loop, `char` represents the current character. If you write
`print(char)`, make sure `char` is the variable you are iterating with.

------------------------------------------------------------------------

## 8. Understanding `break`, `continue`, and `return`

  -----------------------------------------------------------------------
  Keyword                             Meaning
  ----------------------------------- -----------------------------------
  `break`                             Terminates the current loop
                                      immediately

  `continue`                          Skips the rest of the current
                                      iteration and moves to the next
                                      iteration

  `return`                            Exits the current function and
                                      optionally sends back a value
  -----------------------------------------------------------------------

For this problem, `break` is used because we only need the first unique
character.

------------------------------------------------------------------------

## 9. Time and space complexity

Let `n` be the length of the string.

-   First loop: `O(n)` to count the characters.
-   Second loop: at most `O(n)` to find the first unique character.
-   Dictionary storage: `O(k)`, where `k` is the number of distinct
    characters. This is at most `O(n)`.

**Overall time complexity:** `O(n)` on average.

**Space complexity:** `O(k)`, at most `O(n)`.

This is more efficient than repeatedly using `a.count(char)` inside a
loop, which can take `O(n²)` time.

------------------------------------------------------------------------

## 10. Interview-ready explanation

You can explain your approach like this:

> First, I create an empty dictionary to store the frequency of each
> character. I iterate through the string and increment the count if the
> character already exists; otherwise, I insert it with a count of one.
> Once the frequency dictionary is ready, I iterate through the original
> string again to preserve its order. I check whether the current
> character has a frequency of one. As soon as I find one, I print or
> return it and stop the loop using `break`.

------------------------------------------------------------------------

## 11. Practice question

Find the first unique character in:

``` python
a = "swiss"
```

Expected output:

``` text
w
```

Try writing the solution yourself using the dictionary approach and two
`for` loops.

### Remember the core idea

**First loop = Count character frequency.**

**Second loop = Find the first character whose frequency is one.**

**`break` = Stop as soon as the answer is found.**
