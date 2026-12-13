# posixpath runtime API

- Module: posixpath
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:23Z
- Symbols: 43
- Resources: 0

## Runtime symbols

### posixpath

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "_joinrealpath", 
    "_unicode", 
    "_uvarprog", 
    "_varprog", 
    "abspath", 
    "altsep", 
    "basename", 
    "commonprefix", 
    "curdir", 
    "defpath", 
    "devnull", 
    "dirname", 
    "exists", 
    "expanduser", 
    "expandvars", 
    "extsep", 
    "genericpath", 
    "getatime", 
    "getctime", 
    "getmtime", 
    "getsize", 
    "isabs", 
    "isdir", 
    "isfile", 
    "islink", 
    "ismount", 
    "join", 
    "lexists", 
    "normcase", 
    "normpath", 
    "os", 
    "pardir", 
    "pathsep", 
    "realpath", 
    "relpath", 
    "samefile", 
    "sameopenfile", 
    "samestat", 
    "sep", 
    "split", 
    "splitdrive", 
    "splitext", 
    "stat", 
    "supports_unicode_filenames", 
    "sys", 
    "walk", 
    "warnings"
  ]
}

### posixpath._joinrealpath

- Kind: function
- Signature: (path, rest, seen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath._unicode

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

### posixpath._uvarprog

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### posixpath._varprog

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### posixpath.abspath

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.altsep

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### posixpath.basename

- Kind: function
- Signature: (p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.commonprefix

- Kind: function
- Signature: (m)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.curdir

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### posixpath.defpath

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### posixpath.devnull

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### posixpath.dirname

- Kind: function
- Signature: (p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.exists

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.expanduser

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.expandvars

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.extsep

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### posixpath.getatime

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.getctime

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.getmtime

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.getsize

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.isabs

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.isdir

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.isfile

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.islink

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.ismount

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.join

- Kind: function
- Signature: (a, *p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.lexists

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.normcase

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.normpath

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.pardir

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### posixpath.pathsep

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### posixpath.realpath

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.relpath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.samefile

- Kind: function
- Signature: (f1, f2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.sameopenfile

- Kind: function
- Signature: (fp1, fp2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.samestat

- Kind: function
- Signature: (s1, s2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.sep

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### posixpath.split

- Kind: function
- Signature: (p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.splitdrive

- Kind: function
- Signature: (p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.splitext

- Kind: function
- Signature: (p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### posixpath.supports_unicode_filenames

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### posixpath.walk

- Kind: function
- Signature: (top, func, arg)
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

- posixpath._unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- posixpath — IMPORTS → genericpath (Runtime module namespace reference)
- posixpath — IMPORTS → os (Runtime module namespace reference)
- posixpath — IMPORTS → stat (Runtime module namespace reference)
- posixpath — IMPORTS → sys (Runtime module namespace reference)
- posixpath — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:23Z | runtime_introspection | Read-only REPL inventory: 43 symbols and 6 relationships.
