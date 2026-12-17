# gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:46Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Dict", 
    "IQuestsFlag", 
    "List", 
    "Optional", 
    "Union", 
    "absolute_import", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.formatQuests

- Kind: method
- Signature: (cls, vehicle, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/base_flags.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.isFlagSuitable

- Kind: method
- Signature: (cls, questType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/base_flags.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.showQuestsInfo

- Kind: method
- Signature: (cls, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questType", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/base_flags.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:46Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 9 relationships.
