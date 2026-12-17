# holiday_ops_common.ho_account_commands runtime API

- Module: holiday_ops_common.ho_account_commands
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:07Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### holiday_ops_common.ho_account_commands

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CMD_HOLIDAY_OPS_ADD_OLD_TOYS_DEV", 
    "CMD_HOLIDAY_OPS_ADD_RESOURCES_DEV", 
    "CMD_HOLIDAY_OPS_ADD_TOKEN_DEV", 
    "CMD_HOLIDAY_OPS_ADD_TOYS_DEV", 
    "CMD_HOLIDAY_OPS_BUY_GIFT_MACHINE_COINS", 
    "CMD_HOLIDAY_OPS_BUY_MARKETPLACE_ITEM", 
    "CMD_HOLIDAY_OPS_BUY_MASTERY_CHALLENGE_REWARD", 
    "CMD_HOLIDAY_OPS_BUY_SACK_LEVEL", 
    "CMD_HOLIDAY_OPS_CHOOSE_XP_BONUS", 
    "CMD_HOLIDAY_OPS_COMPLETE_GUEST_QUEST", 
    "CMD_HOLIDAY_OPS_CONVERT_RESOURCES", 
    "CMD_HOLIDAY_OPS_GET_HO_PIGGY_BANK_REWARDS", 
    "CMD_HOLIDAY_OPS_MANUAL_RESOURCE_COLLECTING", 
    "CMD_HOLIDAY_OPS_SEE_INVENTORY_TOYS", 
    "CMD_HOLIDAY_OPS_SELECT_DISCOUNT", 
    "CMD_HOLIDAY_OPS_SET_HANGAR_NAME_MASK", 
    "CMD_HOLIDAY_OPS_SLOT_FILL", 
    "CMD_HOLIDAY_OPS_UPGRADE_OBJECT_LEVEL", 
    "ConstInjector", 
    "REQUEST_COOLDOWN", 
    "absolute_import", 
    "constants"
  ]
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_ADD_OLD_TOYS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_ADD_RESOURCES_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_ADD_TOKEN_DEV

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_ADD_TOYS_DEV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_BUY_GIFT_MACHINE_COINS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_BUY_MARKETPLACE_ITEM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_BUY_MASTERY_CHALLENGE_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_BUY_SACK_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_CHOOSE_XP_BONUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_COMPLETE_GUEST_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_CONVERT_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_GET_HO_PIGGY_BANK_REWARDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_MANUAL_RESOURCE_COLLECTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_SEE_INVENTORY_TOYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_SELECT_DISCOUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_SET_HANGAR_NAME_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_SLOT_FILL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.CMD_HOLIDAY_OPS_UPGRADE_OBJECT_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops_common.ho_account_commands.ConstInjector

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

### holiday_ops_common.ho_account_commands.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_account_commands.ConstInjector", 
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

### holiday_ops_common.ho_account_commands.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_account_commands.ConstInjector", 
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

### holiday_ops_common.ho_account_commands.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.ho_account_commands.ConstInjector", 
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

### holiday_ops_common.ho_account_commands.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "HOLIDAY_OPS_BUY_GIFT_MACHINE_COIN", 
    "HOLIDAY_OPS_BUY_MARKETPLACE_ITEM", 
    "HOLIDAY_OPS_BUY_MASTERY_CHALLENGE_REWARD", 
    "HOLIDAY_OPS_BUY_SACK_LEVEL", 
    "HOLIDAY_OPS_CHOOSE_XP_BONUS", 
    "HOLIDAY_OPS_COMPLETE_GUEST_QUEST", 
    "HOLIDAY_OPS_CONVERT_RESOURCES", 
    "HOLIDAY_OPS_GET_HO_PIGGY_BANK_REWARDS", 
    "HOLIDAY_OPS_MANUAL_RESOURCE_COLLECTING", 
    "HOLIDAY_OPS_REROLL_CELEBRITY_QUEST", 
    "HOLIDAY_OPS_SEE_COLLECTION_TOYS", 
    "HOLIDAY_OPS_SEE_INVENTORY_TOYS", 
    "HOLIDAY_OPS_SELECT_DISCOUNT", 
    "HOLIDAY_OPS_SET_HANGAR_NAME_MASK", 
    "HOLIDAY_OPS_SLOT_FILL", 
    "HOLIDAY_OPS_UPGRADE_OBJECT_LEVEL", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.REQUEST_COOLDOWN", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.ho_account_commands.ConstInjector — DECLARES_METHOD → holiday_ops_common.ho_account_commands.ConstInjector._isEligible (Runtime class dictionary)
- holiday_ops_common.ho_account_commands.ConstInjector — DECLARES_METHOD → holiday_ops_common.ho_account_commands.ConstInjector.getExtraAttrs (Runtime class dictionary)
- holiday_ops_common.ho_account_commands.ConstInjector — DECLARES_METHOD → holiday_ops_common.ho_account_commands.ConstInjector.inject (Runtime class dictionary)
- holiday_ops_common.ho_account_commands.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.ho_account_commands.REQUEST_COOLDOWN — INHERITS → constants.REQUEST_COOLDOWN (Runtime class __bases__)
- holiday_ops_common.ho_account_commands.REQUEST_COOLDOWN — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops_common.ho_account_commands — IMPORTS → constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:07Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 7 relationships.
