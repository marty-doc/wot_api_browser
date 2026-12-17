# gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:33Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FortBattleRoomWindowMeta", 
    "RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_setInfoS", 
    "as_setWaitingS", 
    "as_setWindowTitleS", 
    "onBrowseClanBattles", 
    "onCreatedBattleRoom", 
    "onJoinClanBattle", 
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch"
  ]
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setInfoS

- Kind: method
- Signature: (self, visible, message, buttonLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "visible", 
      "message", 
      "buttonLabel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWaitingS

- Kind: method
- Signature: (self, visible, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visible", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWindowTitleS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onBrowseClanBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onCreatedBattleRoom

- Kind: method
- Signature: (self, battleID, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battleID", 
      "peripheryId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onJoinClanBattle

- Kind: method
- Signature: (self, rallyId, slotIndex, peripheryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rallyId", 
      "slotIndex", 
      "peripheryId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/FortBattleRoomWindowMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.RallyMainWindowWithSearch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.as_setWindowTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onBrowseClanBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onCreatedBattleRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.onJoinClanBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.FortBattleRoomWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.rally.RallyMainWindowWithSearch.RallyMainWindowWithSearch (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.FortBattleRoomWindowMeta.RallyMainWindowWithSearch — INHERITS → gui.Scaleform.daapi.view.meta.RallyMainWindowWithSearchMeta.RallyMainWindowWithSearchMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:33Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
