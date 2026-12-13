# py2to3.moves.math runtime API

- Module: py2to3.moves.math
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:28Z
- Symbols: 45
- Resources: 0

## Runtime symbols

### py2to3.moves.math

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "_gcd", 
    "absolute_import", 
    "acos", 
    "acosh", 
    "asin", 
    "asinh", 
    "atan", 
    "atan2", 
    "atanh", 
    "ceil", 
    "copysign", 
    "cos", 
    "cosh", 
    "degrees", 
    "e", 
    "erf", 
    "erfc", 
    "exp", 
    "expm1", 
    "fabs", 
    "factorial", 
    "floor", 
    "fmod", 
    "frexp", 
    "fsum", 
    "gamma", 
    "gcd", 
    "hypot", 
    "isinf", 
    "isnan", 
    "ldexp", 
    "lgamma", 
    "log", 
    "log10", 
    "log1p", 
    "modf", 
    "pi", 
    "pow", 
    "radians", 
    "sin", 
    "sinh", 
    "sqrt", 
    "tan", 
    "tanh", 
    "trunc"
  ]
}

### py2to3.moves.math._gcd

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.acos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

acos(x)

Return the arc cosine (measured in radians) of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.acosh

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

acosh(x)

Return the inverse hyperbolic cosine of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.asin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

asin(x)

Return the arc sine (measured in radians) of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.asinh

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

asinh(x)

Return the inverse hyperbolic sine of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.atan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atan(x)

Return the arc tangent (measured in radians) of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.atan2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atan2(y, x)

Return the arc tangent (measured in radians) of y/x.
Unlike atan(y/x), the signs of both x and y are considered.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.atanh

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atanh(x)

Return the inverse hyperbolic tangent of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.copysign

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

copysign(x, y)

Return x with the sign of y.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.cos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cos(x)

Return the cosine of x (measured in radians).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.cosh

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cosh(x)

Return the hyperbolic cosine of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.degrees

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

degrees(x)

Convert angle x from radians to degrees.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.e

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### py2to3.moves.math.erf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

erf(x)

Error function at x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.erfc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

erfc(x)

Complementary error function at x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.exp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

exp(x)

Return e raised to the power of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.expm1

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

expm1(x)

Return exp(x)-1.
This function avoids the loss of precision involved in the direct evaluation of exp(x)-1 for small x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.fabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fabs(x)

Return the absolute value of the float x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.factorial

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

factorial(x) -> Integral

Find x!. Raise a ValueError if x is negative or non-integral.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.floor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

floor(x)

Return the floor of x as a float.
This is the largest integral value <= x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.fmod

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fmod(x, y)

Return fmod(x, y), according to platform C.  x % y may differ.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.frexp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

frexp(x)

Return the mantissa and exponent of x, as pair (m, e).
m is a float and e is an int, such that x = m * 2.**e.
If x is 0, m and e are both 0.  Else 0.5 <= abs(m) < 1.0.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.fsum

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

fsum(iterable)

Return an accurate floating point sum of values in the iterable.
Assumes IEEE-754 floating point arithmetic.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.gamma

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gamma(x)

Gamma function at x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.gcd

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.hypot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

hypot(x, y)

Return the Euclidean distance, sqrt(x*x + y*y).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.isinf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isinf(x) -> bool

Check if float x is infinite (positive or negative).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.isnan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isnan(x) -> bool

Check if float x is not a number (NaN).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.ldexp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ldexp(x, i)

Return x * (2**i).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.lgamma

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lgamma(x)

Natural logarithm of absolute value of Gamma function at x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.log

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

log(x[, base])

Return the logarithm of x to the given base.
If the base not specified, returns the natural logarithm (base e) of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.log10

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

log10(x)

Return the base 10 logarithm of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.log1p

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

log1p(x)

Return the natural logarithm of 1+x (base e).
The result is computed in a way which is accurate for x near zero.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.modf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

modf(x)

Return the fractional and integer parts of x.  Both results carry the sign
of x and are floats.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.pi

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### py2to3.moves.math.pow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pow(x, y)

Return x**y (x to the power of y).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.radians

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

radians(x)

Convert angle x from degrees to radians.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.sin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sin(x)

Return the sine of x (measured in radians).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.sinh

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sinh(x)

Return the hyperbolic sine of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.sqrt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sqrt(x)

Return the square root of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.tan

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tan(x)

Return the tangent of x (measured in radians).

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.tanh

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

tanh(x)

Return the hyperbolic tangent of x.

Attributes JSON:
{
  "callable": true
}

### py2to3.moves.math.trunc

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

trunc(x:Real) -> Integral

Truncates x to the nearest Integral toward 0. Uses the __trunc__ magic method.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:28Z | runtime_introspection | Read-only REPL inventory: 45 symbols and 0 relationships.
