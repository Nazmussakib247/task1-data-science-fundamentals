"""Task 1: Data Science Fundamentals — illustrative standard-library example.

The tiny values below are invented for demonstration. They are not a real-world
or personal dataset. Run with: python task1_fundamentals.py
"""
from statistics import mean, median, stdev

scores = [12, 18, 18, 22, 30]

print("Illustrative values:", scores)
print("Count:", len(scores))
print("Mean:", mean(scores))
print("Median:", median(scores))
print("Sample standard deviation:", round(stdev(scores), 2))
print("Range:", max(scores) - min(scores))

# Example of basic data types used in a small record.
record = {
    "student_id": "S-001",       # string / identifier (not a quantity)
    "score": 18,                  # integer / numerical
    "passed": True,               # Boolean
    "topic": "statistics",       # categorical text
}
print("Example record:", record)
