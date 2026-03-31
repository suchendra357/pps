## ✅ Subtract two numbers (Python)

Excellent progress: this is direct and done in one snippet.  
Add this to main.py or any script:

```python
def subtract_numbers(a, b):
    return a - b

if __name__ == "__main__":
    x = float(input("Enter first number: "))
    y = float(input("Enter second number: "))
    print("Difference:", subtract_numbers(x, y))
```

- `subtract_numbers(10, 4)` → `6`
- `subtract_numbers(5.5, 2.2)` → `3.3`