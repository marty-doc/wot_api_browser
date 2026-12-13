# blueprints.BlueprintTypes runtime API

- Module: blueprints.BlueprintTypes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:06Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### blueprints.BlueprintTypes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BlueprintTypes", 
    "absolute_import", 
    "singleton"
  ]
}

### blueprints.BlueprintTypes.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### blueprints.BlueprintTypes.singleton

- Kind: function
- Signature: (cls)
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

- blueprints.BlueprintTypes — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:18Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
