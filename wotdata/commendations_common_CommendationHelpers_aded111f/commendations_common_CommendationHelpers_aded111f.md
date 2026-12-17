# commendations_common.CommendationHelpers runtime API

- Module: commendations_common.CommendationHelpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:07Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### commendations_common.CommendationHelpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ARENA_COMPONENT_NAME", 
    "ARENA_CONTROLLER_NAME", 
    "ARENA_PERIOD", 
    "AVATAR_COMPONENT_NAME", 
    "BigWorld", 
    "CommendationStateType", 
    "CommendationStatistics", 
    "CommendationsSource", 
    "CommendationsState", 
    "IS_CLIENT", 
    "TEAM_INFO_LIVETAGS_COMPONENT", 
    "absolute_import", 
    "canCommendNow", 
    "getArenaComponent", 
    "getArenaController", 
    "getAvatarComponent", 
    "getCommendationState", 
    "getTeamInfoLiveTagsComponent", 
    "namedtuple", 
    "typing"
  ]
}

### commendations_common.CommendationHelpers.ARENA_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### commendations_common.CommendationHelpers.ARENA_CONTROLLER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### commendations_common.CommendationHelpers.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### commendations_common.CommendationHelpers.AVATAR_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### commendations_common.CommendationHelpers.CommendationStateType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### commendations_common.CommendationHelpers.CommendationStatistics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CommendationStatistics(received, sent)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "received", 
    "sent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### commendations_common.CommendationHelpers.CommendationStatistics._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics", 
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

### commendations_common.CommendationHelpers.CommendationStatistics._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CommendationStatistics object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics", 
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

### commendations_common.CommendationHelpers.CommendationStatistics._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CommendationStatistics object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics", 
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

### commendations_common.CommendationHelpers.CommendationStatistics.received

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics"
}

### commendations_common.CommendationHelpers.CommendationStatistics.sent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationStatistics"
}

### commendations_common.CommendationHelpers.CommendationsSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CALLOUT", 
    "EARS", 
    "TAB_SCREEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### commendations_common.CommendationHelpers.CommendationsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### commendations_common.CommendationHelpers.CommendationsState._transitionStateOnReceive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.CommendationsState._transitionStateOnSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.CommendationsState.canSend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.CommendationsState.isReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.CommendationsState.isSent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState"
}

### commendations_common.CommendationHelpers.CommendationsState.transition

- Kind: method
- Signature: (self, isSender)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "commendations_common.CommendationHelpers.CommendationsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isSender"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### commendations_common.CommendationHelpers.TEAM_INFO_LIVETAGS_COMPONENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### commendations_common.CommendationHelpers.canCommendNow

- Kind: function
- Signature: (period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/commendations_common/CommendationHelpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.getArenaComponent

- Kind: function
- Signature: (entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/commendations_common/CommendationHelpers.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.getArenaController

- Kind: function
- Signature: (entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/commendations_common/CommendationHelpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.getAvatarComponent

- Kind: function
- Signature: (entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/commendations_common/CommendationHelpers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.getCommendationState

- Kind: function
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/commendations_common/CommendationHelpers.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.getTeamInfoLiveTagsComponent

- Kind: function
- Signature: (entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/commendations_common/CommendationHelpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### commendations_common.CommendationHelpers.namedtuple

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

- commendations_common.CommendationHelpers.CommendationStateType — INHERITS → __builtin__.object (Runtime class __bases__)
- commendations_common.CommendationHelpers.CommendationStatistics — DECLARES_METHOD → commendations_common.CommendationHelpers.CommendationStatistics._asdict (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStatistics — DECLARES_METHOD → commendations_common.CommendationHelpers.CommendationStatistics._make (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStatistics — DECLARES_METHOD → commendations_common.CommendationHelpers.CommendationStatistics._replace (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationStatistics — DECLARES_PROPERTY → commendations_common.CommendationHelpers.CommendationStatistics.received (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationStatistics — DECLARES_PROPERTY → commendations_common.CommendationHelpers.CommendationStatistics.sent (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationStatistics — INHERITS → __builtin__.tuple (Runtime class __bases__)
- commendations_common.CommendationHelpers.CommendationsSource — INHERITS → __builtin__.object (Runtime class __bases__)
- commendations_common.CommendationHelpers.CommendationsState — DECLARES_METHOD → commendations_common.CommendationHelpers.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState — DECLARES_METHOD → commendations_common.CommendationHelpers.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState — DECLARES_METHOD → commendations_common.CommendationHelpers.CommendationsState.canSend (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState — DECLARES_METHOD → commendations_common.CommendationHelpers.CommendationsState.transition (Runtime class dictionary)
- commendations_common.CommendationHelpers.CommendationsState — DECLARES_PROPERTY → commendations_common.CommendationHelpers.CommendationsState.isReceived (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationsState — DECLARES_PROPERTY → commendations_common.CommendationHelpers.CommendationsState.isSent (Runtime property descriptor)
- commendations_common.CommendationHelpers.CommendationsState — INHERITS → enum.IntEnum (Runtime class __bases__)
- commendations_common.CommendationHelpers — IMPORTS → BigWorld (Runtime module namespace reference)
- commendations_common.CommendationHelpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:07Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 17 relationships.
