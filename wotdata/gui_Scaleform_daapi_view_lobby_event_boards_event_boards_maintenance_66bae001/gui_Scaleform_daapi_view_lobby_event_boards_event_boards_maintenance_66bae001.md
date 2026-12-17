# gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:09Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "Event", 
    "EventBoardsMaintenance", 
    "MaintenanceComponentMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_boards_maintenance.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "refresh"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta.refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MaintenanceComponentMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.EventBoardsMaintenance — INHERITS → gui.Scaleform.daapi.view.meta.MaintenanceComponentMeta.MaintenanceComponentMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance.MaintenanceComponentMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:09Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
