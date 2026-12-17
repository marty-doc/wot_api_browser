# struct_helpers runtime API

- Module: struct_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:32Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### struct_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "absolute_import", 
    "pack", 
    "packByte", 
    "unpack", 
    "unpackByte"
  ]
}

### struct_helpers.pack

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

### struct_helpers.packByte

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### struct_helpers.unpack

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

### struct_helpers.unpackByte

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "char"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 6, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:32Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 0 relationships.
