# gui.Scaleform.daapi.view.battle.shared.messages runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:29:10Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PlayerMessages", 
    "VehicleErrorMessages", 
    "VehicleMessages", 
    "absolute_import", 
    "fading_messages", 
    "player_messages", 
    "vehicle_errors", 
    "vehicle_messages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PlayerMessages__onCombatEquipmentUpdated", 
    "_PlayerMessages__onShowDestructibleEntityMessageByCode", 
    "_PlayerMessages__onShowPlayerMessageByKey", 
    "_addGameListeners", 
    "_getPostfixFromEquipment", 
    "_onCombatEquipmentUsed", 
    "_onShowPlayerMessageByCode", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onCombatEquipmentUpdated

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowDestructibleEntityMessageByCode

- Kind: method
- Signature: (self, code, entityID, attackerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "entityID", 
      "attackerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowPlayerMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._getPostfixFromEquipment

- Kind: method
- Signature: (equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onCombatEquipmentUsed

- Kind: method
- Signature: (self, shooterID, eqID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shooterID", 
      "eqID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onShowPlayerMessageByCode

- Kind: method
- Signature: (self, code, postfix, targetID, attackerID, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "postfix", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/player_messages.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_VehicleErrorMessages__onCrosshairLayoutChanged", 
    "_VehicleErrorMessages__onShowVehicleErrorByKey", 
    "_addGameListeners", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_errors.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleMessages__formatEntity", 
    "_VehicleMessages__handleMemoryCriticalMessage", 
    "_VehicleMessages__handleScreenShotMade", 
    "_VehicleMessages__onShowVehicleMessageByCode", 
    "_VehicleMessages__onShowVehicleMessageByKey", 
    "_addGameListeners", 
    "_dispose", 
    "_getPlayerInfo", 
    "_populate", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__formatEntity

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleScreenShotMade

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode

- Kind: method
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "code", 
      "postfix", 
      "entityID", 
      "extra", 
      "equipmentID", 
      "ignoreMessages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entityID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.py", 
    "first_line": 54, 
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

- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onCombatEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowDestructibleEntityMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._PlayerMessages__onShowPlayerMessageByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._getPostfixFromEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onCombatEquipmentUsed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._onShowPlayerMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.PlayerMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onCrosshairLayoutChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._VehicleErrorMessages__onShowVehicleErrorByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleErrorMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__formatEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__handleScreenShotMade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._addGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._getPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.VehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages — IMPORTS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages — IMPORTS → gui.Scaleform.daapi.view.battle.shared.messages.player_messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages — IMPORTS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_errors (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages — IMPORTS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:29:10Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 29 relationships.
