# gui.shared.skill_parameters.formatters runtime API

- Module: gui.shared.skill_parameters.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:30Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.shared.skill_parameters.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "EMPTY_STRING", 
    "ParamMeasureType", 
    "ParamSignType", 
    "R", 
    "VEHICLE_ATTR_TO_KPI_NAME_MAP", 
    "_formatParamValue", 
    "absolute_import", 
    "backport", 
    "decimal_round", 
    "getDescriptionValue", 
    "getKpiDescription", 
    "getKpiValue", 
    "getMeasureText", 
    "getNiceNumberFormat", 
    "getParamSign", 
    "getVehicleParameterText", 
    "typing"
  ]
}

### gui.shared.skill_parameters.formatters.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.skill_parameters.formatters.ParamMeasureType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "METERS", 
    "MPH", 
    "PERCENTS", 
    "PERCENT_GAP", 
    "SECONDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.skill_parameters.formatters.ParamSignType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "MINUS", 
    "PLUS", 
    "SIGN_LESS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.skill_parameters.formatters._formatParamValue

- Kind: function
- Signature: (paramDescrArg, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.getDescriptionValue

- Kind: function
- Signature: (paramDescrArg, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.getKpiDescription

- Kind: function
- Signature: (paramDescrArg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.getKpiValue

- Kind: function
- Signature: (paramDescrArg, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.getMeasureText

- Kind: function
- Signature: (value, perkparamDescrArg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.getNiceNumberFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.getParamSign

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.skill_parameters.formatters.getVehicleParameterText

- Kind: function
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

- gui.shared.skill_parameters.formatters.ParamMeasureType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.skill_parameters.formatters.ParamSignType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.skill_parameters.formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.skill_parameters.formatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:30Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 4 relationships.
