# mimetools runtime API

- Module: mimetools
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:05Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### mimetools

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Message", 
    "_counter", 
    "_counter_lock", 
    "_get_next_counter", 
    "_prefix", 
    "catch_warnings", 
    "choose_boundary", 
    "copybinary", 
    "copyliteral", 
    "decode", 
    "decodetab", 
    "encode", 
    "encodetab", 
    "filterwarnings", 
    "os", 
    "pipethrough", 
    "pipeto", 
    "rfc822", 
    "sys", 
    "tempfile", 
    "uudecode_pipe", 
    "warnpy3k"
  ]
}

### mimetools.Message

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getencoding", 
    "getmaintype", 
    "getparam", 
    "getparamnames", 
    "getplist", 
    "getsubtype", 
    "gettype", 
    "parseplist", 
    "parsetype"
  ], 
  "bases": [
    "rfc822.Message"
  ]
}

### mimetools.Message.getencoding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.getmaintype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.getparam

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.getparamnames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.getplist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.getsubtype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.gettype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.parseplist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.Message.parsetype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools._counter

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### mimetools._get_next_counter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools._prefix

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### mimetools.catch_warnings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### mimetools.choose_boundary

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.copybinary

- Kind: function
- Signature: (input, output)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "input", 
      "output"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.copyliteral

- Kind: function
- Signature: (input, output)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "input", 
      "output"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.decode

- Kind: function
- Signature: (input, output, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "input", 
      "output", 
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.encode

- Kind: function
- Signature: (input, output, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "input", 
      "output", 
      "encoding"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.filterwarnings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "action", 
      "message", 
      "category", 
      "module", 
      "lineno", 
      "append"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.type>", 
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.pipethrough

- Kind: function
- Signature: (input, command, output)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "input", 
      "command", 
      "output"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.pipeto

- Kind: function
- Signature: (input, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "input", 
      "command"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/mimetools.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### mimetools.uudecode_pipe

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### mimetools.warnpy3k

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "message", 
      "category", 
      "stacklevel"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "1"
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 15, 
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

- mimetools.Message — DECLARES_METHOD → mimetools.Message.getencoding (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.getmaintype (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.getparam (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.getparamnames (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.getplist (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.getsubtype (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.gettype (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.parseplist (Runtime class dictionary)
- mimetools.Message — DECLARES_METHOD → mimetools.Message.parsetype (Runtime class dictionary)
- mimetools.Message — INHERITS → rfc822.Message (Runtime class __bases__)
- mimetools.catch_warnings — INHERITS → __builtin__.object (Runtime class __bases__)
- mimetools — IMPORTS → os (Runtime module namespace reference)
- mimetools — IMPORTS → rfc822 (Runtime module namespace reference)
- mimetools — IMPORTS → sys (Runtime module namespace reference)
- mimetools — IMPORTS → tempfile (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:05Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 15 relationships.
