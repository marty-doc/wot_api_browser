# holiday_ops.messenger.m_constants runtime API

- Module: holiday_ops.messenger.m_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:56:37Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### holiday_ops.messenger.m_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ConstInjector", 
    "SCH_CLIENT_MSG_TYPE", 
    "absolute_import", 
    "m_constants"
  ]
}

### holiday_ops.messenger.m_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.messenger.m_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.m_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.messenger.m_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.m_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.messenger.m_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.messenger.m_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.messenger.m_constants.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.messenger.m_constants.ConstInjector — DECLARES_METHOD → holiday_ops.messenger.m_constants.ConstInjector._isEligible (Runtime class dictionary)
- holiday_ops.messenger.m_constants.ConstInjector — DECLARES_METHOD → holiday_ops.messenger.m_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- holiday_ops.messenger.m_constants.ConstInjector — DECLARES_METHOD → holiday_ops.messenger.m_constants.ConstInjector.inject (Runtime class dictionary)
- holiday_ops.messenger.m_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.messenger.m_constants.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.messenger.m_constants.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- holiday_ops.messenger.m_constants — IMPORTS → messenger.m_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:56:37Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
