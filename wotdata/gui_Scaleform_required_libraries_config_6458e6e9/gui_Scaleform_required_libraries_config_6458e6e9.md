# gui.Scaleform.required_libraries_config runtime API

- Module: gui.Scaleform.required_libraries_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:43Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.Scaleform.required_libraries_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 3, 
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
  "callable": true
}

### gui.Scaleform.required_libraries_config.addLobbyRequiredLibraries

- Kind: function
- Signature: (swfList, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.required_libraries_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:43Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
