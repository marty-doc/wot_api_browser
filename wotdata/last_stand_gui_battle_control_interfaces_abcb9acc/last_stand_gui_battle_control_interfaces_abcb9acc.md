# last_stand.gui.battle_control.interfaces runtime API

- Module: last_stand.gui.battle_control.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:58Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_control.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IArenaLoadController", 
    "ILSVOIPController", 
    "absolute_import"
  ]
}

### last_stand.gui.battle_control.interfaces.IArenaLoadController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### last_stand.gui.battle_control.interfaces.IArenaLoadController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.interfaces.IArenaLoadController"
}

### last_stand.gui.battle_control.interfaces.IArenaLoadController.getCtrlScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.interfaces.IArenaLoadController"
}

### last_stand.gui.battle_control.interfaces.IArenaLoadController.spaceLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.interfaces.IArenaLoadController"
}

### last_stand.gui.battle_control.interfaces.IArenaLoadController.spaceLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.interfaces.IArenaLoadController"
}

### last_stand.gui.battle_control.interfaces.IArenaLoadController.updateSpaceLoadProgress

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.interfaces.IArenaLoadController"
}

### last_stand.gui.battle_control.interfaces.ILSVOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### last_stand.gui.battle_control.interfaces.ILSVOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.interfaces.ILSVOIPController"
}

### last_stand.gui.battle_control.interfaces.ILSVOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.interfaces.ILSVOIPController"
}

### last_stand.gui.battle_control.interfaces.ILSVOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.interfaces.ILSVOIPController"
}

### last_stand.gui.battle_control.interfaces.ILSVOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.interfaces.ILSVOIPController"
}

### last_stand.gui.battle_control.interfaces.ILSVOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.interfaces.ILSVOIPController"
}

### last_stand.gui.battle_control.interfaces.ILSVOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_control.interfaces.ILSVOIPController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → last_stand.gui.battle_control.interfaces.IArenaLoadController.arenaLoadCompleted (Runtime class dictionary)
- last_stand.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → last_stand.gui.battle_control.interfaces.IArenaLoadController.getCtrlScope (Runtime class dictionary)
- last_stand.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → last_stand.gui.battle_control.interfaces.IArenaLoadController.spaceLoadCompleted (Runtime class dictionary)
- last_stand.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → last_stand.gui.battle_control.interfaces.IArenaLoadController.spaceLoadStarted (Runtime class dictionary)
- last_stand.gui.battle_control.interfaces.IArenaLoadController — DECLARES_METHOD → last_stand.gui.battle_control.interfaces.IArenaLoadController.updateSpaceLoadProgress (Runtime class dictionary)
- last_stand.gui.battle_control.interfaces.IArenaLoadController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaController (Runtime class __bases__)
- last_stand.gui.battle_control.interfaces.ILSVOIPController — DECLARES_METHOD → last_stand.gui.battle_control.interfaces.ILSVOIPController.toggleChannelConnection (Runtime class dictionary)
- last_stand.gui.battle_control.interfaces.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.interfaces.ILSVOIPController.isJoined (Runtime property descriptor)
- last_stand.gui.battle_control.interfaces.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.interfaces.ILSVOIPController.isTeamChannelAvailable (Runtime property descriptor)
- last_stand.gui.battle_control.interfaces.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.interfaces.ILSVOIPController.isTeamVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.interfaces.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.interfaces.ILSVOIPController.isVoipEnabled (Runtime property descriptor)
- last_stand.gui.battle_control.interfaces.ILSVOIPController — DECLARES_PROPERTY → last_stand.gui.battle_control.interfaces.ILSVOIPController.isVoipSupported (Runtime property descriptor)
- last_stand.gui.battle_control.interfaces.ILSVOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:58Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
