# Hangar runtime API

- Module: Hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:12Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### Hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "activateGroup", 
    "deactivateGroup"
  ]
}

### Hangar.activateGroup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

activateGroup(spaceID: int, groupName: unicode) -> None


Attributes JSON:
{
  "callable": true
}

### Hangar.deactivateGroup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

deactivateGroup(spaceID: int, groupName: unicode) -> None


Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:12Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
