# comp7_core.gui.battle_control.interfaces runtime API

- Module: comp7_core.gui.battle_control.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:28Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_control.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IArenaLoadController", 
    "IComp7VOIPController", 
    "absolute_import"
  ]
}

### comp7_core.gui.battle_control.interfaces.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "arenaLoadCompleted", 
    "getCtrlScope", 
    "spaceLoadCompleted", 
    "spaceLoadStarted", 
    "updateSpaceLoadProgress"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaController"
  ]
}

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.interfaces.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IArenaLoadController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/arena_info/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
}

### comp7_core.gui.battle_control.interfaces.IComp7VOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.interfaces.IComp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/interfaces.py", 
    "first_line": 34, 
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

- comp7_core.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → comp7_core.gui.battle_control.interfaces.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → comp7_core.gui.battle_control.interfaces.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → comp7_core.gui.battle_control.interfaces.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → comp7_core.gui.battle_control.interfaces.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.interfaces.IComp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isJoined (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.interfaces.IComp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7_core.gui.battle_control.interfaces.IComp7VOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:28Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
