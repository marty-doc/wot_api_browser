# nation_change.nation_change_helpers runtime API

- Module: nation_change.nation_change_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:17Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### nation_change.nation_change_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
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
  "attribute_count": 1, 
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
  "owner_class": "nation_change.nation_change_helpers.NationalGroupDataAccumulator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCD", 
      "default"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.VEHICLE_EXTRA_SETTING_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.add

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

add(a, b) -- Same as a + b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "add(a, b) -- Same as a + b.", 
    "kind": "native_callable"
  }
}

### nation_change.nation_change_helpers.contains

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

contains(a, b) -- Same as b in a (note reversed operands).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "contains(a, b) -- Same as b in a (note reversed operands).", 
    "kind": "native_callable"
  }
}

### nation_change.nation_change_helpers.getGroupByVehCompactDescr

- Kind: function
- Signature: (vehCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.getGroupByVehTypeCompactDescr

- Kind: function
- Signature: (vehTypeCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehTypeCompactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.getGroupByVehicleDescr

- Kind: function
- Signature: (vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.getGroupByVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.getMainVehicleInNationGroup

- Kind: function
- Signature: (nationGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationGroupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.getMainVehicleInNationGroupByVehTypeCD

- Kind: function
- Signature: (vehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.getNationGroupID

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.getVehiclesInNationGroup

- Kind: function
- Signature: (groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "groupId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.hasNationGroup

- Kind: function
- Signature: (vehCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.hasNationGroupByVehicleType

- Kind: function
- Signature: (vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.isInSameGroup

- Kind: function
- Signature: (vehTypeNameFrom, vehTypeNameTo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehTypeNameFrom", 
      "vehTypeNameTo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.isMainInNationGroup

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.isMainInNationGroupSafe

- Kind: function
- Signature: (vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.iterInventoryVehiclesInNationGroup

- Kind: function
- Signature: (funcGetVehicleInvID, theVehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "funcGetVehicleInvID", 
      "theVehTypeCompDescr"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.iterVehTypeCDsInNationGroup

- Kind: function
- Signature: (requestVehTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "requestVehTypeCD"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### nation_change.nation_change_helpers.iterVehiclesWithNationGroupInOrder

- Kind: function
- Signature: (vehTypeCompDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehTypeCompDescrs"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/nation_change/nation_change_helpers.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "reduce(function, sequence[, initial]) -> value\n\nApply a function of two arguments cumulatively to the items of a sequence,\nfrom left to right, so as to reduce the sequence to a single value.\nFor example, reduce(lambda x, y: x+y, [1, 2, 3, 4, 5]) calculates\n((((1+2)+3)+4)+5).  If initial is present, it is placed before the items\nof the sequence in the calculation, and serves as a default when the\nsequence is empty.", 
    "kind": "native_callable"
  }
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

- 2026-12-17T13:08:17Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 5 relationships.
