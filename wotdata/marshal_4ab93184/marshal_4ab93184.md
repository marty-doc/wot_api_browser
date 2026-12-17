# marshal runtime API

- Module: marshal
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:18Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### marshal

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

This module contains functions that can read and write Python values in
a binary format. The format is specific to Python, but independent of
machine architecture issues.

Not all Python object types are supported; in general, only objects
whose value is independent from a particular invocation of Python can be
written and read by this module. The following types are supported:
None, integers, long integers, floating point numbers, strings, Unicode
objects, tuples, lists, sets, dictionaries, and code objects, where it
should be understood that tuples, lists and dictionaries are only
supported as long as the values contained therein are themselves
supported; and recursive lists and dictionaries should not be written
(they will cause infinite loops).

Variables:

version -- indicates the format that the module uses. Version 0 is the
    historical format, version 1 (added in Python 2.4) shares interned
    strings and version 2 (added in Python 2.5) uses a binary format for
    floating point numbers. (New in version 2.4)

Functions:

dump() -- write value to a file
load() -- read value from a file
dumps() -- write value to a string
loads() -- read value from a string

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "dump", 
    "dumps", 
    "load", 
    "loads", 
    "version"
  ]
}

### marshal.dump

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dump(value, file[, version])

Write the value on the open file. The value must be a supported type.
The file must be an open file object such as sys.stdout or returned by
open() or os.popen(). It must be opened in binary mode ('wb' or 'w+b').

If the value has (or contains an object that has) an unsupported type, a
ValueError exception is raised — but garbage data will also be written
to the file. The object will not be properly read back by load()

New in version 2.4: The version argument indicates the data format that
dump should use.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dump(value, file[, version])\n\nWrite the value on the open file. The value must be a supported type.\nThe file must be an open file object such as sys.stdout or returned by\nopen() or os.popen(). It must be opened in binary mode ('wb' or 'w+b').\n\nIf the value has (or contains an object that has) an unsupported type, a\nValueError exception is raised — but garbage data will also be written\nto the file. The object will not be properly read back by load()\n\nNew in version 2.4: The version argument indicates the data format that\ndump should use.", 
    "kind": "native_callable"
  }
}

### marshal.dumps

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

dumps(value[, version])

Return the string that would be written to a file by dump(value, file).
The value must be a supported type. Raise a ValueError exception if
value has (or contains an object that has) an unsupported type.

New in version 2.4: The version argument indicates the data format that
dumps should use.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "dumps(value[, version])\n\nReturn the string that would be written to a file by dump(value, file).\nThe value must be a supported type. Raise a ValueError exception if\nvalue has (or contains an object that has) an unsupported type.\n\nNew in version 2.4: The version argument indicates the data format that\ndumps should use.", 
    "kind": "native_callable"
  }
}

### marshal.load

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

load(file)

Read one value from the open file and return it. If no valid value is
read (e.g. because the data has a different Python version’s
incompatible marshal format), raise EOFError, ValueError or TypeError.
The file must be an open file object opened in binary mode ('rb' or
'r+b').

Note: If an object containing an unsupported type was marshalled with
dump(), load() will substitute None for the unmarshallable type.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "load(file)\n\nRead one value from the open file and return it. If no valid value is\nread (e.g. because the data has a different Python version’s\nincompatible marshal format), raise EOFError, ValueError or TypeError.\nThe file must be an open file object opened in binary mode ('rb' or\n'r+b').\n\nNote: If an object containing an unsupported type was marshalled with\ndump(), load() will substitute None for the unmarshallable type.", 
    "kind": "native_callable"
  }
}

### marshal.loads

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

loads(string)

Convert the string to a value. If no valid value is found, raise
EOFError, ValueError or TypeError. Extra characters in the string are
ignored.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "loads(string)\n\nConvert the string to a value. If no valid value is found, raise\nEOFError, ValueError or TypeError. Extra characters in the string are\nignored.", 
    "kind": "native_callable"
  }
}

### marshal.version

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:18Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 0 relationships.
