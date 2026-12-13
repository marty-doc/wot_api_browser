# nation_change.nation_change_helpers runtime API

- Module: nation_change.nation_change_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:41Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### nation_change.nation_change_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "MAIN_VEHICLE_INDEX", 
    "NationalGroupDataAccumulator", 
    "VEHICLE_EXTRA_SETTING_FLAG", 
    "absolute_import", 
    "activeInNationGroup", 
    "add", 
    "contains", 
    "getGroupByVehCompactDescr", 
    "getGroupByVehTypeCompactDescr", 
    "getGroupByVehicleDescr", 
    "getGroupByVehicleType", 
    "getMainVehicleInNationGroup", 
    "getMainVehicleInNationGroupByVehTypeCD", 
    "getNationGroupID", 
    "getVehiclesInNationGroup", 
    "hasNationGroup", 
    "hasNationGroupByVehicleType", 
    "isInSameGroup", 
    "isMainInNationGroup", 
    "isMainInNationGroupSafe", 
    "iterInventoryVehiclesInNationGroup", 
    "iterVehTypeCDsInNationGroup", 
    "iterVehiclesWithNationGroupInOrder", 
    "nation_change", 
    "reduce", 
    "typing", 
    "vehicles"
  ]
}

### nation_change.nation_change_helpers.MAIN_VEHICLE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### nation_change.nation_change_helpers.NationalGroupDataAccumulator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### nation_change.nation_change_helpers.NationalGroupDataAccumulator.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.nation_change_helpers.NationalGroupDataAccumulator"
}

### nation_change.nation_change_helpers.VEHICLE_EXTRA_SETTING_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NONE", 
    "NOT_ACTIVE_IN_NATION_GROUP", 
    "WIPE_MASK"
  ], 
  "bases": []
}

### nation_change.nation_change_helpers.activeInNationGroup

- Kind: function
- Signature: (flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.add

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

add(a, b) -- Same as a + b.

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.contains

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

contains(a, b) -- Same as b in a (note reversed operands).

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getGroupByVehCompactDescr

- Kind: function
- Signature: (vehCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getGroupByVehTypeCompactDescr

- Kind: function
- Signature: (vehTypeCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getGroupByVehicleDescr

- Kind: function
- Signature: (vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getGroupByVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getMainVehicleInNationGroup

- Kind: function
- Signature: (nationGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getMainVehicleInNationGroupByVehTypeCD

- Kind: function
- Signature: (vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getNationGroupID

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.getVehiclesInNationGroup

- Kind: function
- Signature: (groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.hasNationGroup

- Kind: function
- Signature: (vehCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.hasNationGroupByVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.isInSameGroup

- Kind: function
- Signature: (vehTypeNameFrom, vehTypeNameTo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.isMainInNationGroup

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.isMainInNationGroupSafe

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.iterInventoryVehiclesInNationGroup

- Kind: function
- Signature: (funcGetVehicleInvID, theVehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.iterVehiclesWithNationGroupInOrder

- Kind: function
- Signature: (vehTypeCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### nation_change.nation_change_helpers.reduce

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

reduce(function, sequence[, initial]) -> value

Apply a function of two arguments cumulatively to the items of a sequence,
from left to right, so as to reduce the sequence to a single value.
For example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates
((((1+2)+3)+4)+5).  If initial is present, it is placed before the items
of the sequence in the calculation, and serves as a default when the
sequence is empty.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- nation_change.nation_change_helpers.NationalGroupDataAccumulator — DECLARES_METHOD → nation_change.nation_change_helpers.NationalGroupDataAccumulator.get (Runtime class dictionary)
- nation_change.nation_change_helpers.NationalGroupDataAccumulator — INHERITS → __builtin__.dict (Runtime class __bases__)
- nation_change.nation_change_helpers — IMPORTS → items.vehicles (Runtime module namespace reference)
- nation_change.nation_change_helpers — IMPORTS → nation_change (Runtime module namespace reference)
- nation_change.nation_change_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:41Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 5 relationships.
