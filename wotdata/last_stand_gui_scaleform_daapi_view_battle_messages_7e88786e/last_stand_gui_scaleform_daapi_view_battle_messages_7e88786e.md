# last_stand.gui.scaleform.daapi.view.battle.messages runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:51Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "LSPlayerMessages", 
    "LSVehicleErrorMessages", 
    "LSVehicleMessages", 
    "absolute_import", 
    "player_messages", 
    "vehicle_errors", 
    "vehicle_messages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LSPlayerMessages__replaceVehicleName", 
    "_SKIP_MESSAGES", 
    "_getPostfixFromEquipment", 
    "_onCombatEquipmentUsed", 
    "showMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName

- Kind: method
- Signature: (self, argName, vehId, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "argName", 
      "vehId", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._getPostfixFromEquipment

- Kind: method
- Signature: (equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._onCombatEquipmentUsed

- Kind: method
- Signature: (self, shooterID, eqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shooterID", 
      "eqID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/player_messages.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_addGameListeners", 
    "_onPostMortemSwitched", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_errors.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_errors.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_errors.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_SKIP_EVENT_KEYS", 
    "_addGameListeners", 
    "_getPlayerInfo", 
    "_onPostMortemSwitched", 
    "_removeGameListeners", 
    "showMessage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_messages.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_messages.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_messages.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_messages.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra", 
      "postfix"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/messages/vehicle_messages.py", 
    "first_line": 36, 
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

- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._LSPlayerMessages__replaceVehicleName (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSPlayerMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.player_messages.PlayerMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleErrorMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors.VehicleErrorMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._getPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.LSVehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.messages.player_messages (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_errors (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.messages — IMPORTS → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:51Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 18 relationships.
