# helpers.laser_sight_matrix_provider runtime API

- Module: helpers.laser_sight_matrix_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:37Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### helpers.laser_sight_matrix_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LaserSightMatrixProvider", 
    "Math", 
    "absolute_import"
  ]
}

### helpers.laser_sight_matrix_provider.LaserSightMatrixProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LaserSightMatrixProvider__beamLength", 
    "_LaserSightMatrixProvider__beamMatrix", 
    "beamLength", 
    "beamMatrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.laser_sight_matrix_provider.LaserSightMatrixProvider"
}

### helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "helpers.laser_sight_matrix_provider.LaserSightMatrixProvider"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.laser_sight_matrix_provider.LaserSightMatrixProvider — DECLARES_PROPERTY → helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamLength (Runtime property descriptor)
- helpers.laser_sight_matrix_provider.LaserSightMatrixProvider — DECLARES_PROPERTY → helpers.laser_sight_matrix_provider.LaserSightMatrixProvider.beamMatrix (Runtime property descriptor)
- helpers.laser_sight_matrix_provider.LaserSightMatrixProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.laser_sight_matrix_provider — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:37Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
