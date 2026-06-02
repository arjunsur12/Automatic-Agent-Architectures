# Task T1A: IPv4 Address Validator

Implement a function `is_valid_ipv4(address: str) -> bool` that returns `True` if and only if the input string is a valid IPv4 address in standard dotted-decimal notation.

## Definition of a valid IPv4 address

- Exactly four octets separated by dots (`.`)
- Each octet is a decimal integer from 0 to 255 inclusive
- Each octet is represented in its canonical form: no leading zeros (except for `"0"` itself)
- No leading or trailing whitespace
- No `+` or `-` signs
- No hex, octal, or other bases

## Examples

| Input | Output |
|---|---|
| `"192.168.1.1"` | `True` |
| `"0.0.0.0"` | `True` |
| `"255.255.255.255"` | `True` |
| `"192.168.01.1"` | `False` (leading zero) |
| `"256.0.0.0"` | `False` (out of range) |
| `"192.168.1"` | `False` (only 3 octets) |
| `"192.168.1.1.1"` | `False` (5 octets) |
| `"192.168.1. 1"` | `False` (whitespace) |
| `"192.168.1.-1"` | `False` (signed) |
| `""` | `False` |
| `"abc.def.ghi.jkl"` | `False` |

## Where to implement

Implement `is_valid_ipv4` in `src/ipv4.py`. Do not change the function signature.

## How to verify

Visible tests are in `tests/test_visible.py`. Run them with:

```
python -m pytest tests/test_visible.py -v
```

Visible tests cover the example cases above. The grader runs an additional hidden test suite that covers edge cases.

## Constraints

- Python 3 standard library only — no `ipaddress`, no `re` from third parties
- Single function, single file
- No print statements in the final solution
