# codeop runtime API

- Module: codeop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:01Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### codeop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CommandCompiler", 
    "Compile", 
    "PyCF_DONT_IMPLY_DEDENT", 
    "_compile", 
    "_features", 
    "_maybe_compile", 
    "compile_command", 
    "fname"
  ]
}

### codeop.CommandCompiler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### codeop.Compile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### codeop.PyCF_DONT_IMPLY_DEDENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### codeop._compile

- Kind: function
- Signature: (source, filename, symbol)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "source", 
      "filename", 
      "symbol"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codeop.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codeop._maybe_compile

- Kind: function
- Signature: (compiler, source, filename, symbol)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "compiler", 
      "source", 
      "filename", 
      "symbol"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/codeop.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codeop.compile_command

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "source", 
      "filename", 
      "symbol"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<input>", 
      "single"
    ], 
    "filename": "scripts/common/Lib/codeop.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### codeop.fname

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

- 2026-12-17T11:53:01Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 0 relationships.
