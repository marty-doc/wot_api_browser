# traceback runtime API

- Module: traceback
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:23Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### traceback

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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
  "callable": true
}

### traceback._print

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback._some_str

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.extract_stack

- Kind: function
- Signature: (f=, limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.extract_tb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.format_exc

- Kind: function
- Signature: (limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.format_exception

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.format_exception_only

- Kind: function
- Signature: (etype, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.format_list

- Kind: function
- Signature: (extracted_list)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.format_stack

- Kind: function
- Signature: (f=, limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.format_tb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.print_exc

- Kind: function
- Signature: (limit=, file=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.print_exception

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.print_last

- Kind: function
- Signature: (limit=, file=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.print_list

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.print_stack

- Kind: function
- Signature: (f=, limit=, file=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.print_tb

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### traceback.tb_lineno

- Kind: function
- Signature: (tb)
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

- traceback — IMPORTS → linecache (Runtime module namespace reference)
- traceback — IMPORTS → sys (Runtime module namespace reference)
- traceback — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:36:51Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 3 relationships.
