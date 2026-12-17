# live_crc runtime API

- Module: live_crc
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:32Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### live_crc

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ENTER", 
    "EXCLUDE", 
    "EnterTagType", 
    "ExcludeType", 
    "INCLUDE", 
    "IncludeType", 
    "LEAVE", 
    "LeaveTagType", 
    "SelectorType", 
    "_iterDict", 
    "_iterDict2", 
    "_iterDict2__skip", 
    "_iterDict__skip", 
    "_iterList", 
    "_iterList__skip", 
    "_iterSet", 
    "_iterSet__skip", 
    "_sortret", 
    "absolute_import", 
    "adler32_combine", 
    "convert", 
    "convert2", 
    "convert__skip", 
    "copy", 
    "gen_delSubkeys_fn", 
    "gen_extract_fn", 
    "gen_livehash_fn", 
    "gen_mergeCache_fn", 
    "iterAny", 
    "iterAny__skip", 
    "livehash", 
    "livehash1", 
    "livehash1__skip", 
    "livehash1_combine", 
    "livehash2", 
    "livehash2i", 
    "livehashA", 
    "livehashA__skip", 
    "livehashC", 
    "livehashC__skip", 
    "livehashZ", 
    "livehashZ__skip", 
    "livehashZ_combine", 
    "livehash__skip", 
    "livehash__skipDeep_fn", 
    "livehash__skipDeep_fn1", 
    "livehash_combine", 
    "livehash_emptyVal", 
    "pack", 
    "pickle", 
    "t2hashable", 
    "t2sort", 
    "t2sort__skip", 
    "unpack", 
    "zlib"
  ]
}

### live_crc.EnterTagType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EnterTagType__hash"
  ], 
  "bases": []
}

### live_crc.ExcludeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "live_crc.SelectorType"
  ]
}

### live_crc.IncludeType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "live_crc.SelectorType"
  ]
}

### live_crc.LeaveTagType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_LeaveTagType__hash"
  ], 
  "bases": []
}

### live_crc.SelectorType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### live_crc._iterDict

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._iterDict2

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._iterDict2__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._iterDict__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._iterList

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._iterList__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._iterSet

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._iterSet__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc._sortret

- Kind: function
- Signature: (a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "a"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.adler32_combine

- Kind: function
- Signature: (*sums)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### live_crc.convert

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.convert2

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.convert__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.copy

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.gen_delSubkeys_fn

- Kind: function
- Signature: (use={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "use"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.gen_extract_fn

- Kind: function
- Signature: (use={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "use"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.gen_livehash_fn

- Kind: function
- Signature: (use={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "use"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.gen_mergeCache_fn

- Kind: function
- Signature: (overwrite=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "overwrite"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.iterAny

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.iterAny__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash1

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash1__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash1_combine

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### live_crc.livehash2

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash2i

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehashA

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehashA__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehashC

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehashC__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehashZ

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehashZ__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehashZ_combine

- Kind: function
- Signature: (*sums)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### live_crc.livehash__skip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "skip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.set>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash__skipDeep_fn

- Kind: function
- Signature: (skip={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skip"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash__skipDeep_fn1

- Kind: function
- Signature: (skip={})
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skip"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### live_crc.livehash_combine

- Kind: function
- Signature: (*sums)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/live_crc.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### live_crc.livehash_emptyVal

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### live_crc.pack

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Return string containing values v1, v2, ... packed according to fmt.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Return string containing values v1, v2, ... packed according to fmt.", 
    "kind": "native_callable"
  }
}

### live_crc.unpack

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Unpack the string containing packed C structure data, according to fmt.
Requires len(string) == calcsize(fmt).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Unpack the string containing packed C structure data, according to fmt.\nRequires len(string) == calcsize(fmt).", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- live_crc.ExcludeType — INHERITS → live_crc.SelectorType (Runtime class __bases__)
- live_crc.IncludeType — INHERITS → live_crc.SelectorType (Runtime class __bases__)
- live_crc — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- live_crc — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:32Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 4 relationships.
