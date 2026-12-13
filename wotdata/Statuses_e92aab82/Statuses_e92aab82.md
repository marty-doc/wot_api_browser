# Statuses runtime API

- Module: Statuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:21Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### Statuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ContinuousBurstComponent", 
    "FireComponent", 
    "StunComponent"
  ]
}

### Statuses.ContinuousBurstComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Statuses.FireComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Statuses.StunComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Statuses.ContinuousBurstComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Statuses.FireComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Statuses.StunComponent — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:21Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
