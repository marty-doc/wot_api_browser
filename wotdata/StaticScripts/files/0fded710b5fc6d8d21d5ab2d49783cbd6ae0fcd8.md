# Static script analysis

- Source: scripts/client/uilogging/vehicle_mechanics/low_charge_shot/constants.py
- Source type: loose
- Package: 
- SHA-1: a9805027877e9cca45cdd69a5ab7f7fa63d7c3e4
- Status: **SOURCE_PARSED**
- Module: constants

Static evidence does not prove runtime loading, reachability or safety.

## Module

(No module docstring recorded.)

## Classes, functions, methods and assignments

- FEATURE_LOW_CHARGE_SHOT — assignment (line 4)
- LOW_CHARGE_SHOT_SCREEN — assignment (line 5)
- LowChargeShotItems — class (line 7)
  - Bases: str; Enum
- LowChargeShotItems.AIMING_CIRCLE — assignment (line 8)

## Imports and inheritance

- constants -> __future__ (IMPORTS, line 2)
- constants -> enum (IMPORTS, line 3)
- constants.LowChargeShotItems -> str (INHERITS, line 7)
- constants.LowChargeShotItems -> Enum (INHERITS, line 7)

## Function and method calls


## Attribute access


## Control flow and exception handling


## Name references

