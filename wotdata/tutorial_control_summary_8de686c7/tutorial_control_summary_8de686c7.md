# tutorial.control.summary runtime API

- Module: tutorial.control.summary
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:59Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### tutorial.control.summary

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FlagSummary", 
    "FunctionalVarSet", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "VarSummary", 
    "_Flag", 
    "absolute_import", 
    "listvalues", 
    "viewvalues"
  ]
}

### tutorial.control.summary.FlagSummary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "activateFlag", 
    "addFlag", 
    "deactivateFlag", 
    "getDict", 
    "isActiveFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary.FlagSummary.activateFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.addFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.deactivateFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.getDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FlagSummary.isActiveFlag

- Kind: method
- Signature: (self, flagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.FlagSummary"
}

### tutorial.control.summary.FunctionalVarSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getFirstActual"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary.FunctionalVarSet.getFirstActual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.FunctionalVarSet"
}

### tutorial.control.summary.LOG_DEBUG

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.summary.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.summary.VarSummary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "get", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary.VarSummary.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.VarSummary"
}

### tutorial.control.summary.VarSummary.set

- Kind: method
- Signature: (self, varID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary.VarSummary"
}

### tutorial.control.summary._Flag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "isActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.summary._Flag.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary._Flag"
}

### tutorial.control.summary._Flag.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary._Flag"
}

### tutorial.control.summary._Flag.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.summary._Flag"
}

### tutorial.control.summary.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.summary.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- tutorial.control.summary.FlagSummary — DECLARES_METHOD → tutorial.control.summary.FlagSummary.activateFlag (Runtime class dictionary)
- tutorial.control.summary.FlagSummary — DECLARES_METHOD → tutorial.control.summary.FlagSummary.addFlag (Runtime class dictionary)
- tutorial.control.summary.FlagSummary — DECLARES_METHOD → tutorial.control.summary.FlagSummary.deactivateFlag (Runtime class dictionary)
- tutorial.control.summary.FlagSummary — DECLARES_METHOD → tutorial.control.summary.FlagSummary.getDict (Runtime class dictionary)
- tutorial.control.summary.FlagSummary — DECLARES_METHOD → tutorial.control.summary.FlagSummary.isActiveFlag (Runtime class dictionary)
- tutorial.control.summary.FlagSummary — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.summary.FunctionalVarSet — DECLARES_METHOD → tutorial.control.summary.FunctionalVarSet.getFirstActual (Runtime class dictionary)
- tutorial.control.summary.FunctionalVarSet — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.summary.VarSummary — DECLARES_METHOD → tutorial.control.summary.VarSummary.get (Runtime class dictionary)
- tutorial.control.summary.VarSummary — DECLARES_METHOD → tutorial.control.summary.VarSummary.set (Runtime class dictionary)
- tutorial.control.summary.VarSummary — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.summary._Flag — DECLARES_METHOD → tutorial.control.summary._Flag.activate (Runtime class dictionary)
- tutorial.control.summary._Flag — DECLARES_METHOD → tutorial.control.summary._Flag.deactivate (Runtime class dictionary)
- tutorial.control.summary._Flag — DECLARES_METHOD → tutorial.control.summary._Flag.isActive (Runtime class dictionary)
- tutorial.control.summary._Flag — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:59Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 15 relationships.
