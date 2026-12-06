# Agent Test

Autonomous development and code review test project.

## Calculator library

`calculator.py` is a small calculator library that uses only the Python
standard library. It provides six functions, each taking two numbers
(`int` or `float`, positive, negative or zero):

| Function                | Result                  |
| ----------------------- | ----------------------- |
| `add(a, b)`             | `a + b`                 |
| `subtract(a, b)`        | `a - b`                 |
| `multiply(a, b)`        | `a * b`                 |
| `divide(a, b)`          | `a / b` (true division) |
| `power(base, exponent)` | `base ** exponent`      |
| `modulo(a, b)`          | `a % b` (remainder)     |

`divide` always performs true division, so `divide(7, 2)` returns `3.5`.
Dividing by zero (`0`, `0.0` or `-0.0`) raises `ZeroDivisionError`.

`power` follows Python's standard `**` semantics: `power(2, 3)` is `8`,
any base to the exponent `0` is `1`, negative exponents give the
reciprocal (`power(2, -2)` is `0.25`), negative bases work with whole
exponents (`power(-2, 3)` is `-8`), and fractional exponents work for
positive bases (`power(9, 0.5)` is `3.0`). Raising zero to a negative
exponent raises `ZeroDivisionError`.

`modulo` follows Python's standard `%` remainder semantics: the result
has the same sign as the divisor `b`, so `modulo(7, 3)` is `1`,
`modulo(-7, 3)` is `2` and `modulo(7, -3)` is `-2`. Floating-point
operands are supported (`modulo(7.5, 2)` is `1.5`). A zero divisor
(`0`, `0.0` or `-0.0`) raises `ZeroDivisionError`.

### Usage

Run from the repository root (Python 3):

```python
import calculator

calculator.add(2, 3)          # 5
calculator.subtract(4, 10)    # -6
calculator.multiply(-1.5, 2)  # -3.0
calculator.divide(7, 2)       # 3.5
calculator.power(2, -2)       # 0.25
calculator.modulo(-7, 3)      # 2

try:
    calculator.divide(1, 0)
except ZeroDivisionError:
    print("Cannot divide by zero")
```

### Running the tests

The unit tests live in `tests/` and use the standard-library `unittest`
module. From the repository root, run:

```sh
python3 -m unittest discover -v
```
