# codeop runtime API

- Module: codeop
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:35Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### codeop

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": []
}

### codeop.Compile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "callable": true
}

### codeop._maybe_compile

- Kind: function
- Signature: (compiler, source, filename, symbol)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### codeop.compile_command

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-12T22:38:35Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 0 relationships.
