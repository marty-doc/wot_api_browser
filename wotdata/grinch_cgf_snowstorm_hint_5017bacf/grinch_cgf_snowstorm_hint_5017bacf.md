# grinch.cgf.snowstorm_hint runtime API

- Module: grinch.cgf.snowstorm_hint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:00Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### grinch.cgf.snowstorm_hint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AreaTriggerComponent", 
    "CGF", 
    "GrinchSnowstormTriggerComponent", 
    "IBattleSessionProvider", 
    "SnowstormHintSystem", 
    "absolute_import", 
    "dependency", 
    "getVehicleFromGO"
  ]
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addEnterReaction", 
    "addExitReaction", 
    "addFilter", 
    "getObjectsInProximity", 
    "removeEnterReaction", 
    "removeExitReaction"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.addEnterReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addEnterReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addEnterReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.addExitReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addExitReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int


Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addExitReaction(self: Triggers.AreaTriggerComponent, arg0: BW::ScriptObject) -> int\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.addFilter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addFilter(self: Triggers.AreaTriggerComponent, filter: BW::ScriptObject, dynamic: bool = False) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addFilter(self: Triggers.AreaTriggerComponent, filter: BW::ScriptObject, dynamic: bool = False) -> None\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.getObjectsInProximity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent"
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeEnterReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeEnterReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeEnterReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeExitReaction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeExitReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.AreaTriggerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeExitReaction(self: Triggers.AreaTriggerComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.snowstorm_hint.GrinchSnowstormTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider"
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.SnowstormHintSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Activated", 
    "Deactivated", 
    "Reactions", 
    "TriggerAccess", 
    "_SnowstormHintSystem__guiSessionProvider", 
    "_SnowstormHintSystem__onEnter", 
    "_SnowstormHintSystem__onExit", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onEnter

- Kind: method
- Signature: (self, gameObject, snowstormGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.SnowstormHintSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "snowstormGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/snowstorm_hint.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onExit

- Kind: method
- Signature: (self, gameObject, snowstormGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.SnowstormHintSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "snowstormGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/snowstorm_hint.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.SnowstormHintSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.snowstorm_hint.SnowstormHintSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/snowstorm_hint.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.snowstorm_hint.getVehicleFromGO

- Kind: function
- Signature: (spaceID, gameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "spaceID", 
      "gameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/utils.py", 
    "first_line": 25, 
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

- grinch.cgf.snowstorm_hint.AreaTriggerComponent — DECLARES_METHOD → grinch.cgf.snowstorm_hint.AreaTriggerComponent.addEnterReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent — DECLARES_METHOD → grinch.cgf.snowstorm_hint.AreaTriggerComponent.addExitReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent — DECLARES_METHOD → grinch.cgf.snowstorm_hint.AreaTriggerComponent.addFilter (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent — DECLARES_METHOD → grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeEnterReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent — DECLARES_METHOD → grinch.cgf.snowstorm_hint.AreaTriggerComponent.removeExitReaction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent — DECLARES_PROPERTY → grinch.cgf.snowstorm_hint.AreaTriggerComponent.getObjectsInProximity (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.AreaTriggerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- grinch.cgf.snowstorm_hint.GrinchSnowstormTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_METHOD → grinch.cgf.snowstorm_hint.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.snowstorm_hint.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.snowstorm_hint.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.snowstorm_hint.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.snowstorm_hint.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.snowstorm_hint.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — DECLARES_PROPERTY → grinch.cgf.snowstorm_hint.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.cgf.snowstorm_hint.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem — DECLARES_METHOD → grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onEnter (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem — DECLARES_METHOD → grinch.cgf.snowstorm_hint.SnowstormHintSystem._SnowstormHintSystem__onExit (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem — DECLARES_METHOD → grinch.cgf.snowstorm_hint.SnowstormHintSystem.update (Runtime class dictionary)
- grinch.cgf.snowstorm_hint.SnowstormHintSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.snowstorm_hint — IMPORTS → CGF (Runtime module namespace reference)
- grinch.cgf.snowstorm_hint — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:00Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 50 relationships.
