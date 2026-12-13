# strop runtime API

- Module: strop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:50Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### strop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Common string manipulations, optimized for speed.

Always use "import string" rather than referencing
this module directly.

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "atof", 
    "atoi", 
    "atol", 
    "capitalize", 
    "count", 
    "expandtabs", 
    "find", 
    "join", 
    "joinfields", 
    "lower", 
    "lowercase", 
    "lstrip", 
    "maketrans", 
    "replace", 
    "rfind", 
    "rstrip", 
    "split", 
    "splitfields", 
    "strip", 
    "swapcase", 
    "translate", 
    "upper", 
    "uppercase", 
    "whitespace"
  ]
}

### strop.atof

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atof(s) -> float

Return the floating point number represented by the string s.

Attributes JSON:
{
  "callable": true
}

### strop.atoi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atoi(s [,base]) -> int

Return the integer represented by the string s in the given
base, which defaults to 10.  The string s must consist of one
or more digits, possibly preceded by a sign.  If base is 0, it
is chosen from the leading characters of s, 0 for octal, 0x or
0X for hexadecimal.  If base is 16, a preceding 0x or 0X is
accepted.

Attributes JSON:
{
  "callable": true
}

### strop.atol

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atol(s [,base]) -> long

Return the long integer represented by the string s in the
given base, which defaults to 10.  The string s must consist
of one or more digits, possibly preceded by a sign.  If base
is 0, it is chosen from the leading characters of s, 0 for
octal, 0x or 0X for hexadecimal.  If base is 16, a preceding
0x or 0X is accepted.  A trailing L or l is not accepted,
unless base is 0.

Attributes JSON:
{
  "callable": true
}

### strop.capitalize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

capitalize(s) -> string

Return a copy of the string s with only its first character
capitalized.

Attributes JSON:
{
  "callable": true
}

### strop.count

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

count(s, sub[, start[, end]]) -> int

Return the number of occurrences of substring sub in string
s[start:end].  Optional arguments start and end are
interpreted as in slice notation.

Attributes JSON:
{
  "callable": true
}

### strop.expandtabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

expandtabs(string, [tabsize]) -> string

Expand tabs in a string, i.e. replace them by one or more spaces,
depending on the current column and the given tab size (default 8).
The column number is reset to zero after each newline occurring in the
string.  This doesn't understand other non-printing characters.

Attributes JSON:
{
  "callable": true
}

### strop.find

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

find(s, sub [,start [,end]]) -> in

Return the lowest index in s where substring sub is found,
such that sub is contained within s[start,end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

Attributes JSON:
{
  "callable": true
}

### strop.join

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

join(list [,sep]) -> string
joinfields(list [,sep]) -> string

Return a string composed of the words in list, with
intervening occurrences of sep.  Sep defaults to a single
space.

(join and joinfields are synonymous)

Attributes JSON:
{
  "callable": true
}

### strop.joinfields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

join(list [,sep]) -> string
joinfields(list [,sep]) -> string

Return a string composed of the words in list, with
intervening occurrences of sep.  Sep defaults to a single
space.

(join and joinfields are synonymous)

Attributes JSON:
{
  "callable": true
}

### strop.lower

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lower(s) -> string

Return a copy of the string s converted to lowercase.

Attributes JSON:
{
  "callable": true
}

### strop.lowercase

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### strop.lstrip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

lstrip(s) -> string

Return a copy of the string s with leading whitespace removed.

Attributes JSON:
{
  "callable": true
}

### strop.maketrans

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

maketrans(frm, to) -> string

Return a translation table (a string of 256 bytes long)
suitable for use in string.translate.  The strings frm and to
must be of the same length.

Attributes JSON:
{
  "callable": true
}

### strop.replace

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

replace (str, old, new[, maxsplit]) -> string

Return a copy of string str with all occurrences of substring
old replaced by new. If the optional argument maxsplit is
given, only the first maxsplit occurrences are replaced.

Attributes JSON:
{
  "callable": true
}

### strop.rfind

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

rfind(s, sub [,start [,end]]) -> int

Return the highest index in s where substring sub is found,
such that sub is contained within s[start,end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

Attributes JSON:
{
  "callable": true
}

### strop.rstrip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

rstrip(s) -> string

Return a copy of the string s with trailing whitespace removed.

Attributes JSON:
{
  "callable": true
}

### strop.split

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

split(s [,sep [,maxsplit]]) -> list of strings
splitfields(s [,sep [,maxsplit]]) -> list of strings

Return a list of the words in the string s, using sep as the
delimiter string.  If maxsplit is nonzero, splits into at most
maxsplit words.  If sep is not specified, any whitespace string
is a separator.  Maxsplit defaults to 0.

(split and splitfields are synonymous)

Attributes JSON:
{
  "callable": true
}

### strop.splitfields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

split(s [,sep [,maxsplit]]) -> list of strings
splitfields(s [,sep [,maxsplit]]) -> list of strings

Return a list of the words in the string s, using sep as the
delimiter string.  If maxsplit is nonzero, splits into at most
maxsplit words.  If sep is not specified, any whitespace string
is a separator.  Maxsplit defaults to 0.

(split and splitfields are synonymous)

Attributes JSON:
{
  "callable": true
}

### strop.strip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

strip(s) -> string

Return a copy of the string s with leading and trailing
whitespace removed.

Attributes JSON:
{
  "callable": true
}

### strop.swapcase

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

swapcase(s) -> string

Return a copy of the string s with upper case characters
converted to lowercase and vice versa.

Attributes JSON:
{
  "callable": true
}

### strop.translate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

translate(s,table [,deletechars]) -> string

Return a copy of the string s, where all characters occurring
in the optional argument deletechars are removed, and the
remaining characters have been mapped through the given
translation table, which must be a string of length 256.

Attributes JSON:
{
  "callable": true
}

### strop.upper

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

upper(s) -> string

Return a copy of the string s converted to uppercase.

Attributes JSON:
{
  "callable": true
}

### strop.uppercase

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### strop.whitespace

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:50Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 0 relationships.
