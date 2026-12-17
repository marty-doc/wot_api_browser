# operator runtime API

- Module: operator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:15Z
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
  "attribute_count": 64, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "compare_digest(a, b) -> bool\n\nReturn 'a == b'.  This function uses an approach designed to prevent\ntiming analysis, making it appropriate for cryptography.\na and b must both be of the same type: either str (ASCII only),\nor any type that supports the buffer protocol (e.g. bytes).\n\nNote: If a and b are of different lengths, or if an error occurs,\na timing attack could theoretically reveal information about the\ntypes and lengths of a and b--but not their values.\n", 
    "kind": "native_callable"
  }
}

### operator.abs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

abs(a) -- Same as abs(a).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "abs(a) -- Same as abs(a).", 
    "kind": "native_callable"
  }
}

### operator.add

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

add(a, b) -- Same as a + b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "add(a, b) -- Same as a + b.", 
    "kind": "native_callable"
  }
}

### operator.and_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

and_(a, b) -- Same as a & b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "and_(a, b) -- Same as a & b.", 
    "kind": "native_callable"
  }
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
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "concat(a, b) -- Same as a + b, for a and b sequences.", 
    "kind": "native_callable"
  }
}

### operator.contains

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

contains(a, b) -- Same as b in a (note reversed operands).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "contains(a, b) -- Same as b in a (note reversed operands).", 
    "kind": "native_callable"
  }
}

### operator.countOf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

countOf(a, b) -- Return the number of times b occurs in a.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "countOf(a, b) -- Return the number of times b occurs in a.", 
    "kind": "native_callable"
  }
}

### operator.delitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

delitem(a, b) -- Same as del a[b].

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "delitem(a, b) -- Same as del a[b].", 
    "kind": "native_callable"
  }
}

### operator.delslice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

delslice(a, b, c) -- Same as del a[b:c].

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "delslice(a, b, c) -- Same as del a[b:c].", 
    "kind": "native_callable"
  }
}

### operator.div

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

div(a, b) -- Same as a / b when __future__.division is not in effect.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "div(a, b) -- Same as a / b when __future__.division is not in effect.", 
    "kind": "native_callable"
  }
}

### operator.eq

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

eq(a, b) -- Same as a==b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "eq(a, b) -- Same as a==b.", 
    "kind": "native_callable"
  }
}

### operator.floordiv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

floordiv(a, b) -- Same as a // b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "floordiv(a, b) -- Same as a // b.", 
    "kind": "native_callable"
  }
}

### operator.ge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ge(a, b) -- Same as a>=b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ge(a, b) -- Same as a>=b.", 
    "kind": "native_callable"
  }
}

### operator.getitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getitem(a, b) -- Same as a[b].

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getitem(a, b) -- Same as a[b].", 
    "kind": "native_callable"
  }
}

### operator.getslice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getslice(a, b, c) -- Same as a[b:c].

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getslice(a, b, c) -- Same as a[b:c].", 
    "kind": "native_callable"
  }
}

### operator.gt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

gt(a, b) -- Same as a>b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "gt(a, b) -- Same as a>b.", 
    "kind": "native_callable"
  }
}

### operator.iadd

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = iadd(a, b) -- Same as a += b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = iadd(a, b) -- Same as a += b.", 
    "kind": "native_callable"
  }
}

### operator.iand

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = iand(a, b) -- Same as a &= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = iand(a, b) -- Same as a &= b.", 
    "kind": "native_callable"
  }
}

### operator.iconcat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = iconcat(a, b) -- Same as a += b, for a and b sequences.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = iconcat(a, b) -- Same as a += b, for a and b sequences.", 
    "kind": "native_callable"
  }
}

### operator.idiv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = idiv(a, b) -- Same as a /= b when __future__.division is not in effect.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = idiv(a, b) -- Same as a /= b when __future__.division is not in effect.", 
    "kind": "native_callable"
  }
}

### operator.ifloordiv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ifloordiv(a, b) -- Same as a //= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = ifloordiv(a, b) -- Same as a //= b.", 
    "kind": "native_callable"
  }
}

### operator.ilshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ilshift(a, b) -- Same as a <<= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = ilshift(a, b) -- Same as a <<= b.", 
    "kind": "native_callable"
  }
}

### operator.imod

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = imod(a, b) -- Same as a %= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = imod(a, b) -- Same as a %= b.", 
    "kind": "native_callable"
  }
}

### operator.imul

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = imul(a, b) -- Same as a *= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = imul(a, b) -- Same as a *= b.", 
    "kind": "native_callable"
  }
}

### operator.index

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

index(a) -- Same as a.__index__()

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "index(a) -- Same as a.__index__()", 
    "kind": "native_callable"
  }
}

### operator.indexOf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

indexOf(a, b) -- Return the first index of b in a.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "indexOf(a, b) -- Return the first index of b in a.", 
    "kind": "native_callable"
  }
}

### operator.inv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

inv(a) -- Same as ~a.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "inv(a) -- Same as ~a.", 
    "kind": "native_callable"
  }
}

### operator.invert

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

invert(a) -- Same as ~a.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "invert(a) -- Same as ~a.", 
    "kind": "native_callable"
  }
}

### operator.ior

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ior(a, b) -- Same as a |= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = ior(a, b) -- Same as a |= b.", 
    "kind": "native_callable"
  }
}

### operator.ipow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ipow(a, b) -- Same as a **= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = ipow(a, b) -- Same as a **= b.", 
    "kind": "native_callable"
  }
}

### operator.irepeat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = irepeat(a, b) -- Same as a *= b, where a is a sequence, and b is an integer.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = irepeat(a, b) -- Same as a *= b, where a is a sequence, and b is an integer.", 
    "kind": "native_callable"
  }
}

### operator.irshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = irshift(a, b) -- Same as a >>= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = irshift(a, b) -- Same as a >>= b.", 
    "kind": "native_callable"
  }
}

### operator.isCallable

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isCallable(a) -- Same as callable(a).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isCallable(a) -- Same as callable(a).", 
    "kind": "native_callable"
  }
}

### operator.isMappingType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isMappingType(a) -- Return True if a has a mapping type, False otherwise.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isMappingType(a) -- Return True if a has a mapping type, False otherwise.", 
    "kind": "native_callable"
  }
}

### operator.isNumberType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isNumberType(a) -- Return True if a has a numeric type, False otherwise.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isNumberType(a) -- Return True if a has a numeric type, False otherwise.", 
    "kind": "native_callable"
  }
}

### operator.isSequenceType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

isSequenceType(a) -- Return True if a has a sequence type, False otherwise.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "isSequenceType(a) -- Return True if a has a sequence type, False otherwise.", 
    "kind": "native_callable"
  }
}

### operator.is_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

is_(a, b) -- Same as a is b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "is_(a, b) -- Same as a is b.", 
    "kind": "native_callable"
  }
}

### operator.is_not

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

is_not(a, b) -- Same as a is not b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "is_not(a, b) -- Same as a is not b.", 
    "kind": "native_callable"
  }
}

### operator.isub

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = isub(a, b) -- Same as a -= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = isub(a, b) -- Same as a -= b.", 
    "kind": "native_callable"
  }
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
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = itruediv(a, b) -- Same as a /= b when __future__.division is in effect.", 
    "kind": "native_callable"
  }
}

### operator.ixor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

a = ixor(a, b) -- Same as a ^= b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "a = ixor(a, b) -- Same as a ^= b.", 
    "kind": "native_callable"
  }
}

### operator.le

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

le(a, b) -- Same as a<=b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "le(a, b) -- Same as a<=b.", 
    "kind": "native_callable"
  }
}

### operator.lshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lshift(a, b) -- Same as a << b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lshift(a, b) -- Same as a << b.", 
    "kind": "native_callable"
  }
}

### operator.lt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lt(a, b) -- Same as a<b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "lt(a, b) -- Same as a<b.", 
    "kind": "native_callable"
  }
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
  "attribute_count": 0, 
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "mod(a, b) -- Same as a % b.", 
    "kind": "native_callable"
  }
}

### operator.mul

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

mul(a, b) -- Same as a * b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "mul(a, b) -- Same as a * b.", 
    "kind": "native_callable"
  }
}

### operator.ne

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ne(a, b) -- Same as a!=b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ne(a, b) -- Same as a!=b.", 
    "kind": "native_callable"
  }
}

### operator.neg

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

neg(a) -- Same as -a.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "neg(a) -- Same as -a.", 
    "kind": "native_callable"
  }
}

### operator.not_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

not_(a) -- Same as not a.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "not_(a) -- Same as not a.", 
    "kind": "native_callable"
  }
}

### operator.or_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

or_(a, b) -- Same as a | b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "or_(a, b) -- Same as a | b.", 
    "kind": "native_callable"
  }
}

### operator.pos

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pos(a) -- Same as +a.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "pos(a) -- Same as +a.", 
    "kind": "native_callable"
  }
}

### operator.pow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

pow(a, b) -- Same as a ** b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "pow(a, b) -- Same as a ** b.", 
    "kind": "native_callable"
  }
}

### operator.repeat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

repeat(a, b) -- Return a * b, where a is a sequence, and b is an integer.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "repeat(a, b) -- Return a * b, where a is a sequence, and b is an integer.", 
    "kind": "native_callable"
  }
}

### operator.rshift

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

rshift(a, b) -- Same as a >> b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "rshift(a, b) -- Same as a >> b.", 
    "kind": "native_callable"
  }
}

### operator.sequenceIncludes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sequenceIncludes(a, b) -- Same as b in a (note reversed operands; deprecated).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sequenceIncludes(a, b) -- Same as b in a (note reversed operands; deprecated).", 
    "kind": "native_callable"
  }
}

### operator.setitem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setitem(a, b, c) -- Same as a[b] = c.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setitem(a, b, c) -- Same as a[b] = c.", 
    "kind": "native_callable"
  }
}

### operator.setslice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

setslice(a, b, c, d) -- Same as a[b:c] = d.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setslice(a, b, c, d) -- Same as a[b:c] = d.", 
    "kind": "native_callable"
  }
}

### operator.sub

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sub(a, b) -- Same as a - b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "sub(a, b) -- Same as a - b.", 
    "kind": "native_callable"
  }
}

### operator.truediv

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

truediv(a, b) -- Same as a / b when __future__.division is in effect.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "truediv(a, b) -- Same as a / b when __future__.division is in effect.", 
    "kind": "native_callable"
  }
}

### operator.truth

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

truth(a) -- Return True if a is true, False otherwise.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "truth(a) -- Return True if a is true, False otherwise.", 
    "kind": "native_callable"
  }
}

### operator.xor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

xor(a, b) -- Same as a ^ b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "xor(a, b) -- Same as a ^ b.", 
    "kind": "native_callable"
  }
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

- 2026-12-17T11:45:15Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 3 relationships.
