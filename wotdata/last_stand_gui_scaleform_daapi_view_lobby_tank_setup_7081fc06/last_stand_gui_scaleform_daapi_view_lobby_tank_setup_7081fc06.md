# last_stand.gui.scaleform.daapi.view.lobby.tank_setup runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby.tank_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:19Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LSHangarConsumableSlotContextMenu", 
    "LS_CM_HANDLER_TYPE", 
    "absolute_import", 
    "context_menu", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_putOnAction", 
    "_showInfo", 
    "_sqGen", 
    "_unloadAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._doPutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._putOnAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._unloadAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LS_CM_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LS_BATTLE_RESULTS", 
    "TANK_SETUP_LS_HANGAR_CONSUMABLE_SLOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/__init__.py", 
    "first_line": 12, 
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

- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._doPutOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._getOptionCustomData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._getVehicleItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._putOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._showInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu._unloadAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LSHangarConsumableSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.LS_CM_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup — IMPORTS → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:19Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
