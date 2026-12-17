# gui.impl.lobby.common.lobby_header_utils runtime API

- Module: gui.impl.lobby.common.lobby_header_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:21Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.lobby_header_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HEADER_BUTTONS_COUNTERS_CHANGED_EVENT", 
    "_EXT_FIGHT_BUTTON_TOOLTIP_GETTERS", 
    "absolute_import", 
    "findExtensionTooltip", 
    "registerFightButtonTooltipGetter"
  ]
}

### gui.impl.lobby.common.lobby_header_utils.HEADER_BUTTONS_COUNTERS_CHANGED_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.common.lobby_header_utils.findExtensionTooltip

- Kind: function
- Signature: (pValidation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/lobby_header_utils.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.lobby_header_utils.registerFightButtonTooltipGetter

- Kind: function
- Signature: (getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/lobby_header_utils.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:21Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 0 relationships.
