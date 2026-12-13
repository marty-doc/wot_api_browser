# Crypto.Util.number runtime API

- Module: Crypto.Util.number
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:53Z
- Symbols: 47
- Resources: 0

## Runtime symbols

### Crypto.Util.number

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BytesIO", 
    "GCD", 
    "GetRandomNumber_DeprecationWarning", 
    "PowmInsecureWarning", 
    "_fastmath", 
    "_import_Random", 
    "_rabinMillerTest", 
    "_warn", 
    "b", 
    "bchr", 
    "bignum", 
    "bord", 
    "bstr", 
    "bytes_to_long", 
    "ceil_div", 
    "ceil_shift", 
    "exact_div", 
    "exact_log2", 
    "floor_div", 
    "getPrime", 
    "getRandomInteger", 
    "getRandomNBitInteger", 
    "getRandomNumber", 
    "getRandomRange", 
    "getStrongPrime", 
    "inverse", 
    "isPrime", 
    "long2str", 
    "long_to_bytes", 
    "math", 
    "sieve_base", 
    "size", 
    "str2long", 
    "struct", 
    "sys", 
    "tobytes", 
    "tostr", 
    "warnings"
  ]
}

### Crypto.Util.number.BytesIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "close", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "readline", 
    "readlines", 
    "seek", 
    "tell", 
    "truncate", 
    "write", 
    "writelines"
  ], 
  "bases": []
}

### Crypto.Util.number.BytesIO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.getvalue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.BytesIO.writelines

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Crypto.Util.number.BytesIO"
}

### Crypto.Util.number.GCD

- Kind: function
- Signature: (x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.GetRandomNumber_DeprecationWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoDeprecationWarning"
  ]
}

### Crypto.Util.number.PowmInsecureWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "Crypto.pct_warnings.CryptoRuntimeWarning"
  ]
}

### Crypto.Util.number._fastmath

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### Crypto.Util.number._import_Random

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number._rabinMillerTest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number._warn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Issue a warning, or maybe ignore it or raise an exception.

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.b

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.bchr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.bignum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Crypto.Util.number.bord

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.bstr

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.bytes_to_long

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.ceil_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.ceil_shift

- Kind: function
- Signature: (n, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.exact_div

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.exact_log2

- Kind: function
- Signature: (num)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.floor_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.getPrime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.getRandomInteger

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.getRandomNBitInteger

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.getRandomNumber

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.getRandomRange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.getStrongPrime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.inverse

- Kind: function
- Signature: (u, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.isPrime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.long2str

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.long_to_bytes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.size

- Kind: function
- Signature: (N)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.str2long

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.tobytes

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Crypto.Util.number.tostr

- Kind: function
- Signature: (bs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.close (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.flush (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.getvalue (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.isatty (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.next (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.read (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.readline (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.readlines (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.seek (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.tell (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.truncate (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.write (Runtime class dictionary)
- Crypto.Util.number.BytesIO — DECLARES_METHOD → Crypto.Util.number.BytesIO.writelines (Runtime class dictionary)
- Crypto.Util.number.GetRandomNumber_DeprecationWarning — INHERITS → Crypto.pct_warnings.CryptoDeprecationWarning (Runtime class __bases__)
- Crypto.Util.number.PowmInsecureWarning — INHERITS → Crypto.pct_warnings.CryptoRuntimeWarning (Runtime class __bases__)
- Crypto.Util.number.bignum — INHERITS → __builtin__.object (Runtime class __bases__)
- Crypto.Util.number — IMPORTS → math (Runtime module namespace reference)
- Crypto.Util.number — IMPORTS → struct (Runtime module namespace reference)
- Crypto.Util.number — IMPORTS → sys (Runtime module namespace reference)
- Crypto.Util.number — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:05Z | runtime_introspection | Read-only REPL inventory: 47 symbols and 20 relationships.
