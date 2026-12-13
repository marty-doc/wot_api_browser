# gui.impl.lobby.crew.crew_helpers.stepper_calculator runtime API

- Module: gui.impl.lobby.crew.crew_helpers.stepper_calculator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:36Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.stepper_calculator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 17, 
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
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator._countResultAndConvertToFreeXp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getLevelDownXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getLevelUpXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getMaxPossibleValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getSkillDownXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.getSkillUpXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setAquiringPersonalXp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setCurrentTankman

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setInitialPossibleValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator.setManualInputPossibleValues

- Kind: method
- Signature: (self, possibleCount, possibleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.FreeXpStepperCalculator"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache"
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
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.stepper_calculator.IItemsCache"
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
  "callable": true
}

### gui.impl.lobby.crew.crew_helpers.stepper_calculator.getSkillsLevelsForXp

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

- 2026-12-12T22:56:23Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 21 relationships.
