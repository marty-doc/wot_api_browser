# vehicles.mechanics.common.mechanic_models runtime API

- Module: vehicles.mechanics.common.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:37Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### vehicles.mechanics.common.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IMechanicWithVariants", 
    "MechanicParamsWithVariants", 
    "ReprInjector", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.common.mechanic_models.IMechanicWithVariants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.common.mechanic_models.IMechanicWithVariants.mechanicVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_models.IMechanicWithVariants"
}

### vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

### vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants.mechanicVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants"
}

### vehicles.mechanics.common.mechanic_models.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.common.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.common.mechanic_models.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicles.mechanics.common.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.common.mechanic_models.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.common.mechanic_models.IMechanicWithVariants — DECLARES_PROPERTY → vehicles.mechanics.common.mechanic_models.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_models.IMechanicWithVariants — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants — DECLARES_PROPERTY → vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.common.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.common.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.common.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.common.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:37Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
