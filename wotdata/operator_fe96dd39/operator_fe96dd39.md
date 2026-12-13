# operator runtime API

- Module: operator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:19Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### operator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Operator interface.

This module exports a set of functions implemented in C corresponding
to the intrinsic operators of Python.  For example, operator.add(x, y)
is equivalent to the expression x+y.  The function names are those
used for special methods; variants without leading and trailing
'__' are also provided for convenience.

Attributes JSON:
{
  "attribute_count": 117, 
  "attribute_names": [
    "_compare_digest", 
    "abs", 
    "add", 
    "and_", 
    "attrgetter", 
    "concat", 
    "contains", 
    "countOf", 
    "delitem", 
    "delslice", 
    "div", 
    "eq", 
    "floordiv", 
    "ge", 
    "getitem", 
    "getslice", 
    "gt", 
    "iadd", 
    "iand", 
    "iconcat", 
    "idiv", 
    "ifloordiv", 
    "ilshift", 
    "imod", 
    "imul", 
    "index", 
    "indexOf", 
    "inv", 
    "invert", 
    "ior", 
    "ipow", 
    "irepeat", 
    "irshift", 
    "isCallable", 
    "isMappingType", 
    "isNumberType", 
    "isSequenceType", 
    "is_", 
    "is_not", 
    "isub", 
    "itemgetter", 
    "itruediv", 
    "ixor", 
    "le", 
    "lshift", 
    "lt", 
    "methodcaller", 
    "mod", 
    "mul", 
    "ne", 
    "neg", 
    "not_", 
    "or_", 
    "pos", 
    "pow", 
    "repeat", 
    "rshift", 
    "sequenceIncludes", 
    "setitem", 
    "setslice", 
    "sub", 
    "truediv", 
    "truth", 
    "xor"
  ]
}

### operator._compare_digest

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

compare_digest(a, b) -> bool

Return 'a == b'.  This function uses an approach designed to prevent
timing analysis, making it appropriate for cryptography.
a and b must both be of the same type: either str (ASCII only),
or any type that supports the buffer protocol (e.g. bytes).

Note: If a and b are of different lengths, or if an error occurs,
a timing attack could theoretically reveal information about the
types and lengths of a and b--but not their values.


Attributes JSON:
{
  "callable": true
}

### operator.abs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

abs(a) -- Same as abs(a).

Attributes JSON:
{
  "callable": true
}

### operator.add

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

add(a, b) -- Same as a + b.

Attributes JSON:
{
  "callable": true
}

### operator.and_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

and_(a, b) -- Same as a & b.

Attributes JSON:
{
  "callable": true
}

### operator.attrgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### operator.concat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

concat(a, b) -- Same as a + b, for a and b sequences.

Attributes JSON:
{
  "callable": true
}

### operator.contains

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

contains(a, b) -- Same as b in a (note reversed operands).

Attributes JSON:
{
  "callable": true
}

### operator.countOf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

countOf(a, b) -- Return the number of times b occurs in a.

Attributes JSON:
{
  "callable": true
}

### operator.delitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

delitem(a, b) -- Same as del a[b].

Attributes JSON:
{
  "callable": true
}

### operator.delslice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

delslice(a, b, c) -- Same as del a[b:c].

Attributes JSON:
{
  "callable": true
}

### operator.div

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

div(a, b) -- Same as a / b when __future__.division is not in effect.

Attributes JSON:
{
  "callable": true
}

### operator.eq

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

eq(a, b) -- Same as a==b.

Attributes JSON:
{
  "callable": true
}

### operator.floordiv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

floordiv(a, b) -- Same as a // b.

Attributes JSON:
{
  "callable": true
}

### operator.ge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ge(a, b) -- Same as a>=b.

Attributes JSON:
{
  "callable": true
}

### operator.getitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getitem(a, b) -- Same as a[b].

Attributes JSON:
{
  "callable": true
}

### operator.getslice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getslice(a, b, c) -- Same as a[b:c].

Attributes JSON:
{
  "callable": true
}

### operator.gt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gt(a, b) -- Same as a>b.

Attributes JSON:
{
  "callable": true
}

### operator.iadd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = iadd(a, b) -- Same as a += b.

Attributes JSON:
{
  "callable": true
}

### operator.iand

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = iand(a, b) -- Same as a &= b.

Attributes JSON:
{
  "callable": true
}

### operator.iconcat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = iconcat(a, b) -- Same as a += b, for a and b sequences.

Attributes JSON:
{
  "callable": true
}

### operator.idiv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = idiv(a, b) -- Same as a /= b when __future__.division is not in effect.

Attributes JSON:
{
  "callable": true
}

### operator.ifloordiv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ifloordiv(a, b) -- Same as a //= b.

Attributes JSON:
{
  "callable": true
}

### operator.ilshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ilshift(a, b) -- Same as a <<= b.

Attributes JSON:
{
  "callable": true
}

### operator.imod

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = imod(a, b) -- Same as a %= b.

Attributes JSON:
{
  "callable": true
}

### operator.imul

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = imul(a, b) -- Same as a *= b.

Attributes JSON:
{
  "callable": true
}

### operator.index

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

index(a) -- Same as a.__index__()

Attributes JSON:
{
  "callable": true
}

### operator.indexOf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

indexOf(a, b) -- Return the first index of b in a.

Attributes JSON:
{
  "callable": true
}

### operator.inv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

inv(a) -- Same as ~a.

Attributes JSON:
{
  "callable": true
}

### operator.invert

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

invert(a) -- Same as ~a.

Attributes JSON:
{
  "callable": true
}

### operator.ior

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ior(a, b) -- Same as a |= b.

Attributes JSON:
{
  "callable": true
}

### operator.ipow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ipow(a, b) -- Same as a **= b.

Attributes JSON:
{
  "callable": true
}

### operator.irepeat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = irepeat(a, b) -- Same as a *= b, where a is a sequence, and b is an integer.

Attributes JSON:
{
  "callable": true
}

### operator.irshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = irshift(a, b) -- Same as a >>= b.

Attributes JSON:
{
  "callable": true
}

### operator.isCallable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isCallable(a) -- Same as callable(a).

Attributes JSON:
{
  "callable": true
}

### operator.isMappingType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isMappingType(a) -- Return True if a has a mapping type, False otherwise.

Attributes JSON:
{
  "callable": true
}

### operator.isNumberType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isNumberType(a) -- Return True if a has a numeric type, False otherwise.

Attributes JSON:
{
  "callable": true
}

### operator.isSequenceType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isSequenceType(a) -- Return True if a has a sequence type, False otherwise.

Attributes JSON:
{
  "callable": true
}

### operator.is_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

is_(a, b) -- Same as a is b.

Attributes JSON:
{
  "callable": true
}

### operator.is_not

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

is_not(a, b) -- Same as a is not b.

Attributes JSON:
{
  "callable": true
}

### operator.isub

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = isub(a, b) -- Same as a -= b.

Attributes JSON:
{
  "callable": true
}

### operator.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### operator.itruediv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = itruediv(a, b) -- Same as a /= b when __future__.division is in effect.

Attributes JSON:
{
  "callable": true
}

### operator.ixor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ixor(a, b) -- Same as a ^= b.

Attributes JSON:
{
  "callable": true
}

### operator.le

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

le(a, b) -- Same as a<=b.

Attributes JSON:
{
  "callable": true
}

### operator.lshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lshift(a, b) -- Same as a << b.

Attributes JSON:
{
  "callable": true
}

### operator.lt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lt(a, b) -- Same as a<b.

Attributes JSON:
{
  "callable": true
}

### operator.methodcaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

methodcaller(name, ...) --> methodcaller object

Return a callable object that calls the given method on its operand.
After f = methodcaller('name'), the call f(r) returns r.name().
After g = methodcaller('name', 'date', foo=1), the call g(r) returns
r.name('date', foo=1).

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### operator.mod

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

mod(a, b) -- Same as a % b.

Attributes JSON:
{
  "callable": true
}

### operator.mul

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

mul(a, b) -- Same as a * b.

Attributes JSON:
{
  "callable": true
}

### operator.ne

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ne(a, b) -- Same as a!=b.

Attributes JSON:
{
  "callable": true
}

### operator.neg

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

neg(a) -- Same as -a.

Attributes JSON:
{
  "callable": true
}

### operator.not_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

not_(a) -- Same as not a.

Attributes JSON:
{
  "callable": true
}

### operator.or_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

or_(a, b) -- Same as a | b.

Attributes JSON:
{
  "callable": true
}

### operator.pos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pos(a) -- Same as +a.

Attributes JSON:
{
  "callable": true
}

### operator.pow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pow(a, b) -- Same as a ** b.

Attributes JSON:
{
  "callable": true
}

### operator.repeat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

repeat(a, b) -- Return a * b, where a is a sequence, and b is an integer.

Attributes JSON:
{
  "callable": true
}

### operator.rshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

rshift(a, b) -- Same as a >> b.

Attributes JSON:
{
  "callable": true
}

### operator.sequenceIncludes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sequenceIncludes(a, b) -- Same as b in a (note reversed operands; deprecated).

Attributes JSON:
{
  "callable": true
}

### operator.setitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setitem(a, b, c) -- Same as a[b] = c.

Attributes JSON:
{
  "callable": true
}

### operator.setslice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setslice(a, b, c, d) -- Same as a[b:c] = d.

Attributes JSON:
{
  "callable": true
}

### operator.sub

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sub(a, b) -- Same as a - b.

Attributes JSON:
{
  "callable": true
}

### operator.truediv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

truediv(a, b) -- Same as a / b when __future__.division is in effect.

Attributes JSON:
{
  "callable": true
}

### operator.truth

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

truth(a) -- Return True if a is true, False otherwise.

Attributes JSON:
{
  "callable": true
}

### operator.xor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

xor(a, b) -- Same as a ^ b.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- operator.attrgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- operator.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- operator.methodcaller — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:49Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 3 relationships.
