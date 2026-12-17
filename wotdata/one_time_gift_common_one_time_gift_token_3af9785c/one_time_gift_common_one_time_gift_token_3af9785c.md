# one_time_gift_common.one_time_gift_token runtime API

- Module: one_time_gift_common.one_time_gift_token
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:44Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### one_time_gift_common.one_time_gift_token

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ADDITIONAL_REWARD_BLOCKER", 
    "COLLECTOR_REWARD_BLOCKER", 
    "FULL_BRANCH_BLOCKER", 
    "LAUNCH_ID", 
    "NEWBIE_BRANCH_BLOCKER", 
    "PREFIX", 
    "RewardType", 
    "Token", 
    "WDR_BRANCH_BLOCKER", 
    "WDR_COMPENSATION_BLOCKER", 
    "_getVehicleName", 
    "absolute_import", 
    "generateBranchToken", 
    "getBranchString", 
    "isBranchToken", 
    "isOneTimeGiftToken", 
    "namedtuple", 
    "typing", 
    "vehicles"
  ]
}

### one_time_gift_common.one_time_gift_token.ADDITIONAL_REWARD_BLOCKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.COLLECTOR_REWARD_BLOCKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.FULL_BRANCH_BLOCKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.LAUNCH_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### one_time_gift_common.one_time_gift_token.NEWBIE_BRANCH_BLOCKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.RewardType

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

### one_time_gift_common.one_time_gift_token.Token

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Token(prefix, branch, giftSummary)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "branch", 
    "giftSummary", 
    "prefix"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### one_time_gift_common.one_time_gift_token.Token._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift_common.one_time_gift_token.Token", 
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

### one_time_gift_common.one_time_gift_token.Token._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Token object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "one_time_gift_common.one_time_gift_token.Token", 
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

### one_time_gift_common.one_time_gift_token.Token._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Token object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "one_time_gift_common.one_time_gift_token.Token", 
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

### one_time_gift_common.one_time_gift_token.Token.branch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.Token.giftSummary

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.Token.prefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift_common.one_time_gift_token.Token"
}

### one_time_gift_common.one_time_gift_token.WDR_BRANCH_BLOCKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token.WDR_COMPENSATION_BLOCKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift_common.one_time_gift_token._getVehicleName

- Kind: function
- Signature: (vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/common/one_time_gift_common/one_time_gift_token.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_token.generateBranchToken

- Kind: function
- Signature: (rewardType, branch, isPlayerNewbie, giftSummary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "rewardType", 
      "branch", 
      "isPlayerNewbie", 
      "giftSummary"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/common/one_time_gift_common/one_time_gift_token.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_token.getBranchString

- Kind: function
- Signature: (branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/common/one_time_gift_common/one_time_gift_token.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_token.isBranchToken

- Kind: function
- Signature: (token, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "token", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/common/one_time_gift_common/one_time_gift_token.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_token.isOneTimeGiftToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/common/one_time_gift_common/one_time_gift_token.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift_common.one_time_gift_token.namedtuple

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

- one_time_gift_common.one_time_gift_token.RewardType — INHERITS → enum.Enum (Runtime class __bases__)
- one_time_gift_common.one_time_gift_token.Token — DECLARES_METHOD → one_time_gift_common.one_time_gift_token.Token._asdict (Runtime class dictionary)
- one_time_gift_common.one_time_gift_token.Token — DECLARES_METHOD → one_time_gift_common.one_time_gift_token.Token._make (Runtime class dictionary)
- one_time_gift_common.one_time_gift_token.Token — DECLARES_METHOD → one_time_gift_common.one_time_gift_token.Token._replace (Runtime class dictionary)
- one_time_gift_common.one_time_gift_token.Token — DECLARES_PROPERTY → one_time_gift_common.one_time_gift_token.Token.branch (Runtime property descriptor)
- one_time_gift_common.one_time_gift_token.Token — DECLARES_PROPERTY → one_time_gift_common.one_time_gift_token.Token.giftSummary (Runtime property descriptor)
- one_time_gift_common.one_time_gift_token.Token — DECLARES_PROPERTY → one_time_gift_common.one_time_gift_token.Token.prefix (Runtime property descriptor)
- one_time_gift_common.one_time_gift_token.Token — INHERITS → __builtin__.tuple (Runtime class __bases__)
- one_time_gift_common.one_time_gift_token — IMPORTS → items.vehicles (Runtime module namespace reference)
- one_time_gift_common.one_time_gift_token — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:44Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 10 relationships.
