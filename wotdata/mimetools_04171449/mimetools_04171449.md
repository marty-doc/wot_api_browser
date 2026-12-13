# mimetools runtime API

- Module: mimetools
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:37Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### mimetools

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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
  "attribute_count": 12, 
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
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getmaintype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getparam

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getparamnames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getplist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.getsubtype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.gettype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.parseplist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
}

### mimetools.Message.parsetype

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "mimetools.Message"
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
  "callable": true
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
  "attribute_count": 8, 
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
  "callable": true
}

### mimetools.copybinary

- Kind: function
- Signature: (input, output)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetools.copyliteral

- Kind: function
- Signature: (input, output)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetools.decode

- Kind: function
- Signature: (input, output, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetools.encode

- Kind: function
- Signature: (input, output, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetools.filterwarnings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetools.pipethrough

- Kind: function
- Signature: (input, command, output)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### mimetools.pipeto

- Kind: function
- Signature: (input, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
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

- 2026-12-13T12:34:37Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 15 relationships.
