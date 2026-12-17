# one_time_gift_common.one_time_gift_constants runtime API

- Module: one_time_gift_common.one_time_gift_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:42Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### one_time_gift_common.one_time_gift_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BRANCHES", 
    "BRANCH_BY_REWARD", 
    "BranchListType", 
    "EVENT_NAME", 
    "Enum", 
    "LAUNCH_ID", 
    "MAX_OTG_VEH_LEVEL", 
    "MIN_OTG_VEH_LEVEL", 
    "OTG_BRANCHES_CONFIG_PATH", 
    "OTG_ERROR_CODES", 
    "OTG_GAME_PARAMS_KEY", 
    "RewardType", 
    "SENIORITY_AWARDS_RECEIVED_TOKEN", 
    "TechTreeBranch", 
    "absolute_import", 
    "namedtuple"
  ]
}

### one_time_gift_common.one_time_gift_constants.BranchListType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### one_time_gift_common.one_time_gift_constants.EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift_common.one_time_gift_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift_common.one_time_gift_constants.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_constants.LAUNCH_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_constants.MAX_OTG_VEH_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_constants.MIN_OTG_VEH_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_constants.OTG_BRANCHES_CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_constants.OTG_ERROR_CODES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISABLED", 
    "NOT_ACTIVE", 
    "NOT_AVAILABLE", 
    "NOT_OWNED", 
    "RENTED", 
    "REWARD_RECEIVED", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift_common.one_time_gift_constants.OTG_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_constants.RewardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDITIONAL_REWARD", 
    "COLLECTOR_REWARD", 
    "FULL_BRANCH", 
    "NEWBIE_BRANCH", 
    "WDR_BRANCH", 
    "WDR_COMPENSATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### one_time_gift_common.one_time_gift_constants.SENIORITY_AWARDS_RECEIVED_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TechTreeBranch(branchId, vehCDs)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branchId", 
    "vehCDs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TechTreeBranch object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TechTreeBranch object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch.branchId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch"
}

### one_time_gift_common.one_time_gift_constants.TechTreeBranch.vehCDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_constants.TechTreeBranch"
}

### one_time_gift_common.one_time_gift_constants.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- one_time_gift_common.one_time_gift_constants.BranchListType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.Enum — DECLARES_METHOD → one_time_gift_common.one_time_gift_constants.Enum._convert (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.OTG_ERROR_CODES — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.RewardType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch — DECLARES_METHOD → one_time_gift_common.one_time_gift_constants.TechTreeBranch._asdict (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch — DECLARES_METHOD → one_time_gift_common.one_time_gift_constants.TechTreeBranch._make (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch — DECLARES_METHOD → one_time_gift_common.one_time_gift_constants.TechTreeBranch._replace (Runtime class dictionary)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch — DECLARES_PROPERTY → one_time_gift_common.one_time_gift_constants.TechTreeBranch.branchId (Runtime property descriptor)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch — DECLARES_PROPERTY → one_time_gift_common.one_time_gift_constants.TechTreeBranch.vehCDs (Runtime property descriptor)
- one_time_gift_common.one_time_gift_constants.TechTreeBranch — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:42Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 11 relationships.
