# traceback runtime API

- Module: traceback
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:23Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### traceback

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_format_final_exc_line", 
    "_print", 
    "_some_str", 
    "extract_stack", 
    "extract_tb", 
    "format_exc", 
    "format_exception", 
    "format_exception_only", 
    "format_list", 
    "format_stack", 
    "format_tb", 
    "linecache", 
    "print_exc", 
    "print_exception", 
    "print_last", 
    "print_list", 
    "print_stack", 
    "print_tb", 
    "sys", 
    "tb_lineno", 
    "types"
  ]
}

### traceback._format_final_exc_line

- Kind: function
- Signature: (etype, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "etype", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback._print

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "file", 
      "str", 
      "terminator"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "\n"
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback._some_str

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.extract_stack

- Kind: function
- Signature: (f=, limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "f", 
      "limit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.extract_tb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tb", 
      "limit"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.format_exc

- Kind: function
- Signature: (limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "limit"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.format_exception

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "etype", 
      "value", 
      "tb", 
      "limit"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.format_exception_only

- Kind: function
- Signature: (etype, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "etype", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.format_list

- Kind: function
- Signature: (extracted_list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "extracted_list"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.format_stack

- Kind: function
- Signature: (f=, limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "f", 
      "limit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.format_tb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tb", 
      "limit"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.print_exc

- Kind: function
- Signature: (limit=, file=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "limit", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.print_exception

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "etype", 
      "value", 
      "tb", 
      "limit", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.print_last

- Kind: function
- Signature: (limit=, file=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "limit", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.print_list

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "extracted_list", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.print_stack

- Kind: function
- Signature: (f=, limit=, file=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "f", 
      "limit", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.print_tb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tb", 
      "limit", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### traceback.tb_lineno

- Kind: function
- Signature: (tb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tb"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/traceback.py", 
    "first_line": 315, 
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

- traceback — IMPORTS → linecache (Runtime module namespace reference)
- traceback — IMPORTS → sys (Runtime module namespace reference)
- traceback — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:23Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 3 relationships.
