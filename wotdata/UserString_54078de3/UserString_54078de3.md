# UserString runtime API

- Module: UserString
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:09Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### UserString

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "MutableString", 
    "UserString", 
    "collections", 
    "sys"
  ]
}

### UserString.MutableString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "immutable", 
    "insert"
  ], 
  "bases": [
    "UserString.UserString", 
    "_abcoll.MutableSequence"
  ]
}

### UserString.MutableString.immutable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.MutableString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.MutableString.insert

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.MutableString", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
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
    "_abcoll.Sequence"
  ]
}

### UserString.UserString.capitalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.center

- Kind: method
- Signature: (self, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### UserString.UserString.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sub", 
      "start", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "2147483647"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.decode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "encoding", 
      "errors"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.endswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "suffix", 
      "start", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "2147483647"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.expandtabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabsize"
    ], 
    "code_flags": 67, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.find

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sub", 
      "start", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "2147483647"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sub", 
      "start", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "2147483647"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.isalnum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.isalpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.isdecimal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.isdigit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.islower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.isnumeric

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.isspace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.istitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.isupper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.join

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.ljust

- Kind: method
- Signature: (self, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### UserString.UserString.lower

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.lstrip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chars"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.partition

- Kind: method
- Signature: (self, sep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sep"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.replace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "old", 
      "new", 
      "maxsplit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.rfind

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sub", 
      "start", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "2147483647"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.rindex

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "sub", 
      "start", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "2147483647"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.rjust

- Kind: method
- Signature: (self, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### UserString.UserString.rpartition

- Kind: method
- Signature: (self, sep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sep"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.rsplit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sep", 
      "maxsplit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "-1"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.rstrip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chars"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.split

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sep", 
      "maxsplit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "-1"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keepends"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.startswith

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "prefix", 
      "start", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "2147483647"
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.strip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chars"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.swapcase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.title

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.translate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### UserString.UserString.upper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### UserString.UserString.zfill

- Kind: method
- Signature: (self, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UserString.UserString", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "width"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/UserString.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- UserString.MutableString — DECLARES_METHOD → UserString.MutableString.immutable (Runtime class dictionary)
- UserString.MutableString — DECLARES_METHOD → UserString.MutableString.insert (Runtime class dictionary)
- UserString.MutableString — INHERITS → UserString.UserString (Runtime class __bases__)
- UserString.MutableString — INHERITS → _abcoll.MutableSequence (Runtime class __bases__)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.capitalize (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.center (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.count (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.decode (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.encode (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.endswith (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.expandtabs (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.find (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.index (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.isalnum (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.isalpha (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.isdecimal (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.isdigit (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.islower (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.isnumeric (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.isspace (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.istitle (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.isupper (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.join (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.ljust (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.lower (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.lstrip (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.partition (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.replace (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.rfind (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.rindex (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.rjust (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.rpartition (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.rsplit (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.rstrip (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.split (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.splitlines (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.startswith (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.strip (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.swapcase (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.title (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.translate (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.upper (Runtime class dictionary)
- UserString.UserString — DECLARES_METHOD → UserString.UserString.zfill (Runtime class dictionary)
- UserString.UserString — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- UserString — IMPORTS → collections (Runtime module namespace reference)
- UserString — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:09Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 46 relationships.
