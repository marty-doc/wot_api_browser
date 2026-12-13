# past.builtins.misc runtime API

- Module: past.builtins.misc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:11Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### past.builtins.misc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "Mapping", 
    "PY2", 
    "PY3", 
    "apply", 
    "chr", 
    "cmp", 
    "exec_", 
    "execfile", 
    "inspect", 
    "intern", 
    "math", 
    "numbers", 
    "oct", 
    "raw_input", 
    "reload", 
    "sys", 
    "unichr", 
    "unicode", 
    "unicode_literals", 
    "xrange"
  ]
}

### past.builtins.misc.Mapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "values"
  ], 
  "bases": [
    "_abcoll.Sized", 
    "_abcoll.Iterable", 
    "_abcoll.Container"
  ]
}

### past.builtins.misc.Mapping.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "past.builtins.misc.Mapping"
}

### past.builtins.misc.Mapping.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "past.builtins.misc.Mapping"
}

### past.builtins.misc.Mapping.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "past.builtins.misc.Mapping"
}

### past.builtins.misc.Mapping.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "past.builtins.misc.Mapping"
}

### past.builtins.misc.Mapping.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "past.builtins.misc.Mapping"
}

### past.builtins.misc.Mapping.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "past.builtins.misc.Mapping"
}

### past.builtins.misc.Mapping.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "past.builtins.misc.Mapping"
}

### past.builtins.misc.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.builtins.misc.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.builtins.misc.apply

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

apply(object[, args[, kwargs]]) -> value

Call a callable object with positional arguments taken from the tuple args,
and keyword arguments taken from the optional dictionary kwargs.
Note that classes are callable, as are instances with a __call__() method.

Deprecated since release 2.3. Instead, use the extended call syntax:
    function(*args, **keywords).

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.chr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

chr(i) -> character

Return a string of one character with ordinal i; 0 <= i < 256.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.cmp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

cmp(x, y) -> integer

Return negative if x<y, zero if x==y, positive if x>y.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.exec_

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.execfile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

execfile(filename[, globals[, locals]])

Read and execute a Python script from a file.
The globals and locals are dictionaries, defaulting to the current
globals and locals.  If only globals is given, locals defaults to it.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.oct

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

oct(number) -> string

Return the octal representation of an integer or long integer.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.raw_input

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

raw_input([prompt]) -> string

Read a string from standard input.  The trailing newline is stripped.
If the user hits EOF (Unix: Ctl-D, Windows: Ctl-Z+Return), raise EOFError.
On Unix, GNU readline is used if enabled.  The prompt string, if given,
is printed without a trailing newline before reading.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.reload

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reload(module) -> module

Reload the module.  The module must have been successfully imported before.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.unichr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

Attributes JSON:
{
  "callable": true
}

### past.builtins.misc.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### past.builtins.misc.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- past.builtins.misc.Mapping — DECLARES_METHOD → past.builtins.misc.Mapping.get (Runtime class dictionary)
- past.builtins.misc.Mapping — DECLARES_METHOD → past.builtins.misc.Mapping.items (Runtime class dictionary)
- past.builtins.misc.Mapping — DECLARES_METHOD → past.builtins.misc.Mapping.iteritems (Runtime class dictionary)
- past.builtins.misc.Mapping — DECLARES_METHOD → past.builtins.misc.Mapping.iterkeys (Runtime class dictionary)
- past.builtins.misc.Mapping — DECLARES_METHOD → past.builtins.misc.Mapping.itervalues (Runtime class dictionary)
- past.builtins.misc.Mapping — DECLARES_METHOD → past.builtins.misc.Mapping.keys (Runtime class dictionary)
- past.builtins.misc.Mapping — DECLARES_METHOD → past.builtins.misc.Mapping.values (Runtime class dictionary)
- past.builtins.misc.Mapping — INHERITS → _abcoll.Container (Runtime class __bases__)
- past.builtins.misc.Mapping — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- past.builtins.misc.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- past.builtins.misc.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- past.builtins.misc.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- past.builtins.misc — IMPORTS → inspect (Runtime module namespace reference)
- past.builtins.misc — IMPORTS → math (Runtime module namespace reference)
- past.builtins.misc — IMPORTS → numbers (Runtime module namespace reference)
- past.builtins.misc — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:11Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 16 relationships.
