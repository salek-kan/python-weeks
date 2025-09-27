---
title: "Week 1: Python Basics"
due date: 2025-09-29
status: "completed"
---
# Python Basics
### Weekly project
A humorous Madlibs story template, using basic python concepts, prompting the user for several pieces of information to fill the blanks.
### Objectives
- Document your code
- Understand basic syntax, variables, and fundamental data types
- Print and format strings in python (`fstrings` and `.format()` )
- Perform basic `input()` operations, and type conversions
- Follow styling conventions
### Tasks
1. Print “Hello, World!”
2. Implicit vs. explicit type conversions
3. Use basic string manipulation
4. Practice type annotation
5. Document every python file
6. Check your code style with PEP8
7. Write a small account summary from different user input types (name, balance,…etc)
### Challenges
- The main challenge was reading manual pages, I opt to a different approach rather than reading the whole thing; I instead think of a use case than try to apply it with the language tools
- `input()` returns an empty string when no value is passed, and if explicitly converted to a `bool` it evaluate to false.

*This week was fairly simple*
### Retrospective
- bools are ints apperantly (sort of); `bool` is a sub class of `int` it does makes sense for someone coming from C, but it is weird since `True + True` and the output is `2`
- Python does A LOT of implicit type conversions
- `f-strings` are faster than `.format()`, foramt specifiers are cool.
- type annotation is a really good practice, but it seems to be hated and "slows down the code"
- I thought triple were used only for documentation; turns out they for a long formatted text (an email for example)
- `print()` is not glazed enough
### Resources
- https://docs.python.org/3/library/string.html
- https://www.scaler.com/topics/python/implicit-type-conversion-in-python/
- https://www.pythonmorsels.com/booleans-are-integers/
