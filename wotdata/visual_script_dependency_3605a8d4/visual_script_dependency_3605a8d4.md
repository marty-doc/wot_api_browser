# visual_script.dependency runtime API

- Module: visual_script.dependency
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:55Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### visual_script.dependency

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IS_VS_EDITOR", 
    "absolute_import", 
    "dependencyImporter", 
    "dependencyMocker", 
    "import_module", 
    "sys", 
    "typing", 
    "with_metaclass"
  ]
}

### visual_script.dependency.IS_VS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### visual_script.dependency.dependencyImporter

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.dependency.dependencyMocker

- Kind: function
- Signature: (*modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.dependency.import_module

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### visual_script.dependency.with_metaclass

- Kind: function
- Signature: (meta, *bases)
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

- visual_script.dependency — IMPORTS → sys (Runtime module namespace reference)
- visual_script.dependency — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:55Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
