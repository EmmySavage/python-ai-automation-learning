Day 13 – Functions and Collections in Python
What I learned
How to pass a list into a function.
How to process multiple dictionaries inside a function.
How to combine functions, loops and accumulators.
How to reuse one function with different collections of data.
Why return should be outside the loop when calculating a complete total.
Practical application
Created a reusable expense calculator that processes
multiple business expense records.
Key concept
Functions can receive collections of data, process
them and return useful results.
return total  >>>>> is outside the loop but inside the function.
Why does this matter?
We want Python to finish processing every sales record before returning the final total.
If we put return inside the loop, the function would stop after processing the first record.
This is an important detail to watch when writing functions that process collections.
