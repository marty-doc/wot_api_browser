# gui.game_loading.preferences runtime API

- Module: gui.game_loading.preferences
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:09Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.game_loading.preferences

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GameLoadingPreferences", 
    "SECTION_NAME", 
    "typing"
  ]
}

### gui.game_loading.preferences.GameLoadingPreferences

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_gameLoadingPrefs", 
    "getLoadingMax", 
    "setLoadingMax"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.preferences.GameLoadingPreferences.getLoadingMax

- Kind: method
- Signature: (self, slideID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.preferences.GameLoadingPreferences", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slideID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/preferences.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.preferences.GameLoadingPreferences.setLoadingMax

- Kind: method
- Signature: (self, slideID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.preferences.GameLoadingPreferences", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slideID", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/preferences.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.preferences.SECTION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.preferences.GameLoadingPreferences — DECLARES_METHOD → gui.game_loading.preferences.GameLoadingPreferences.getLoadingMax (Runtime class dictionary)
- gui.game_loading.preferences.GameLoadingPreferences — DECLARES_METHOD → gui.game_loading.preferences.GameLoadingPreferences.setLoadingMax (Runtime class dictionary)
- gui.game_loading.preferences.GameLoadingPreferences — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.preferences — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:09Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
