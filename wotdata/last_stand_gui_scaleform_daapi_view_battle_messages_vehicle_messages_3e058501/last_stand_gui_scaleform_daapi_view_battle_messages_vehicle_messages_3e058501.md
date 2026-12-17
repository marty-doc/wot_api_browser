# last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages runtime API

- Module: last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:53Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LSVehicleMessages", 
    "VehicleMessages", 
    "absolute_import"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages.showMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages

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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode

- Kind: method
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._addGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._getPlayerInfo

- Kind: method
- Signature: (self, entityID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

### last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._removeGameListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages", 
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

- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._getPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._onPostMortemSwitched (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages.showMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.LSVehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._addGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._dispose (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._getPlayerInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages._removeGameListeners (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.messages.vehicle_messages.VehicleMessages — INHERITS → gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:53Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
