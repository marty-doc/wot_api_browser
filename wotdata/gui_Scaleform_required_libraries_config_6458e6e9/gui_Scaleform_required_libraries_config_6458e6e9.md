# gui.Scaleform.required_libraries_config runtime API

- Module: gui.Scaleform.required_libraries_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:36Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.required_libraries_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ADDITIONAL_BATTLE_REQUIRED_LIBRARIES", 
    "BATTLE_REQUIRED_LIBRARIES", 
    "LOBBY_REQUIRED_LIBRARIES", 
    "SoftException", 
    "absolute_import", 
    "addBattleRequiredLibraries", 
    "addLobbyRequiredLibraries"
  ]
}

### gui.Scaleform.required_libraries_config.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.required_libraries_config.addBattleRequiredLibraries

- Kind: function
- Signature: (swfList, arenaGuiType, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "swfList", 
      "arenaGuiType", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/required_libraries_config.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.required_libraries_config.addLobbyRequiredLibraries

- Kind: function
- Signature: (swfList, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "swfList", 
      "personality"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/required_libraries_config.py", 
    "first_line": 29, 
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

- gui.Scaleform.required_libraries_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:36Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
