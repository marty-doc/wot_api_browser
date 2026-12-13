# helpers.drr_scale runtime API

- Module: helpers.drr_scale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:15Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### helpers.drr_scale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "DRR_EPSILON_VALUE", 
    "DRR_MAX_SCALE_VALUE", 
    "DRR_MAX_STEP_VALUE", 
    "DRR_MIN_SCALE_VALUE", 
    "PERCENT_MODIFIER", 
    "absolute_import", 
    "changeScaleByStep", 
    "decimal_round", 
    "division", 
    "getPercent", 
    "normalizeScale", 
    "stepDown", 
    "stepUp"
  ]
}

### helpers.drr_scale.DRR_EPSILON_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.DRR_MAX_SCALE_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.DRR_MAX_STEP_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.DRR_MIN_SCALE_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.PERCENT_MODIFIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.drr_scale.changeScaleByStep

- Kind: function
- Signature: (offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.drr_scale.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.drr_scale.getPercent

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.drr_scale.normalizeScale

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.drr_scale.stepDown

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.drr_scale.stepUp

- Kind: function
- Signature: ()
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

- helpers.drr_scale — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:15Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 1 relationships.
