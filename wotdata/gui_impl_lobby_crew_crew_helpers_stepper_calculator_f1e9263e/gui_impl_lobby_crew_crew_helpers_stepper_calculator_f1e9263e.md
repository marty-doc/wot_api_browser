# gui.impl.lobby.crew.crew_helpers.stepper_calculator runtime API

- Module: gui.impl.lobby.crew.crew_helpers.stepper_calculator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:52Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.stepper_calculator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FreeXpStepperCalculator", 
    "IItemsCache", 
    "MAX_SKILL_LEVEL", 
    "ceil", 
    "dependency", 
    "getSkillsLevelsForXp"
  ]
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_FreeXpStepperCalculator__convertToFreeXp", 
    "_countResultAndConvertToFreeXp", 
    "getLevelDownXpCost", 
    "getLevelUpXpCost", 
    "getMaxPossibleValue", 
    "getSkillDownXpCost", 
    "getSkillUpXpCost", 
    "itemsCache", 
    "setAquiringPersonalXp", 
    "setCurrentTankman", 
    "setInitialPossibleValues", 
    "setManualInputPossibleValues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator._FreeXpStepperCalculator__convertToFreeXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator._countResultAndConvertToFreeXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getLevelDownXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getLevelUpXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getMaxPossibleValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getSkillDownXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getSkillUpXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setAquiringPersonalXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setCurrentTankman

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setInitialPossibleValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setManualInputPossibleValues

- Kind: method
- Signature: (self, possibleCount, possibleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "possibleCount", 
      "possibleLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/stepper_calculator.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.ceil

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

ceil(x)

Return the ceiling of x as a float.
This is the smallest integral value >= x.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "ceil(x)\n\nReturn the ceiling of x as a float.\nThis is the smallest integral value >= x.", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.getSkillsLevelsForXp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankman", 
      "possibleXp"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator._FreeXpStepperCalculator__convertToFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator._countResultAndConvertToFreeXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getLevelDownXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getLevelUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getMaxPossibleValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getSkillDownXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getSkillUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setAquiringPersonalXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setCurrentTankman (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setInitialPossibleValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setManualInputPossibleValues (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.stepper_calculator — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:52Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
