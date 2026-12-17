# gui.marathon.marathon_constants runtime API

- Module: gui.marathon.marathon_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:51Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.marathon.marathon_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AWARD_TOKENS_FORMAT", 
    "BUYING_BUTTON_ICON_ALIGN", 
    "CONST_CONTAINER", 
    "MISSION_TAB_FORMAT", 
    "MarathonFlagTooltip", 
    "MarathonState", 
    "MarathonWarning", 
    "ONE_DAY", 
    "ONE_HOUR", 
    "R", 
    "R_BUYING_PANEL", 
    "R_TITLE_TOOLTIP", 
    "TIME_FORMAT_DAYS", 
    "TIME_FORMAT_HOURS", 
    "TIME_FORMAT_TO_TIME_UNIT", 
    "TOKEN_COUNT_INDEX", 
    "ZERO_TIME"
  ]
}

### gui.marathon.marathon_constants.AWARD_TOKENS_FORMAT

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_constants.BUYING_BUTTON_ICON_ALIGN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_constants.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.marathon.marathon_constants.MISSION_TAB_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_constants.MarathonFlagTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASE", 
    "BaseTooltip", 
    "COUNTDOWN", 
    "CountdownHeaderTooltip", 
    "PROGRESS", 
    "ProgressHeaderTooltip", 
    "SimpleTextHeaderTooltip", 
    "TEXT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.marathon.marathon_constants.MarathonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_STATE", 
    "ENABLED_STATE", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED", 
    "UNKNOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.marathon.marathon_constants.MarathonWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NONE", 
    "WRONG_BATTLE_TYPE", 
    "WRONG_VEH_TYPE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.marathon.marathon_constants.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.marathon.marathon_constants.ONE_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.marathon.marathon_constants.TIME_FORMAT_DAYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_constants.TIME_FORMAT_HOURS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_constants.TOKEN_COUNT_INDEX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### gui.marathon.marathon_constants.ZERO_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.marathon.marathon_constants.CONST_CONTAINER — DECLARES_METHOD → gui.marathon.marathon_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.marathon.marathon_constants.CONST_CONTAINER — DECLARES_METHOD → gui.marathon.marathon_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.marathon.marathon_constants.CONST_CONTAINER — DECLARES_METHOD → gui.marathon.marathon_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.marathon.marathon_constants.CONST_CONTAINER — DECLARES_METHOD → gui.marathon.marathon_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.marathon.marathon_constants.CONST_CONTAINER — DECLARES_METHOD → gui.marathon.marathon_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.marathon.marathon_constants.CONST_CONTAINER — DECLARES_METHOD → gui.marathon.marathon_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.marathon.marathon_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_constants.MarathonFlagTooltip — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_constants.MarathonState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_constants.MarathonWarning — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:51Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 10 relationships.
