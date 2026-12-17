# battle_royale.abilities.shot_passion runtime API

- Module: battle_royale.abilities.shot_passion
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:53Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### battle_royale.abilities.shot_passion

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Any", 
    "BattleRoyaleEquipments", 
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "EventsSubscriber", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "Math", 
    "ShotPassionComponent", 
    "ShotPassionNodeComponent", 
    "ShotPassionSystem", 
    "TankNodeNames", 
    "TankPartNames", 
    "UpgradeInProgressComponent", 
    "VehicleShotPassionComponent", 
    "_GUN_LENGTH_RANGES", 
    "_NODE_NAME_IDX", 
    "absolute_import", 
    "dependency", 
    "getEffectSuffixForGunLength", 
    "loadAppearancePrefab", 
    "math_utils", 
    "registerComponent", 
    "vehicles"
  ]
}

### battle_royale.abilities.shot_passion.BattleRoyaleEquipments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AFTER_BURNING", 
    "ARCADE_SMOKE", 
    "BERSERKER", 
    "BOMBER", 
    "CLING_BRANDER", 
    "CORRODING_SHOT", 
    "FIRE_CIRCLE", 
    "HEAL_POINT", 
    "KAMIKAZE", 
    "LARGE_REPAIRKIT", 
    "MINE_FIELD", 
    "REGENERATION_KIT", 
    "REPAIR_POINT", 
    "SELF_BUFF", 
    "SHOT_PASSION", 
    "SMOKE", 
    "SMOKE_WITH_DAMAGE", 
    "THUNDER_STRIKE", 
    "TRAP_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

### battle_royale.abilities.shot_passion.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

### battle_royale.abilities.shot_passion.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

### battle_royale.abilities.shot_passion.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.shot_passion.ComponentProperty"
}

### battle_royale.abilities.shot_passion.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.EventsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.IBattleSessionProvider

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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

### battle_royale.abilities.shot_passion.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

### battle_royale.abilities.shot_passion.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

### battle_royale.abilities.shot_passion.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

### battle_royale.abilities.shot_passion.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

### battle_royale.abilities.shot_passion.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider"
}

### battle_royale.abilities.shot_passion.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.IBattleSessionProvider", 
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

### battle_royale.abilities.shot_passion.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.shot_passion.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### battle_royale.abilities.shot_passion.ShotPassionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode", 
    "turretNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.ShotPassionNodeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectTemplate", 
    "group", 
    "maxAnimationStage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.ShotPassionSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "Reactions", 
    "ShotPassionAccess", 
    "ShotPassionNodeAccess", 
    "UpgradeDeactivated", 
    "VehicleShotPassionActivated", 
    "_ShotPassionSystem__guiSessionProvider", 
    "_ShotPassionSystem__launch", 
    "_ShotPassionSystem__onEquipmentComponentUpdated", 
    "_ShotPassionSystem__setupPostLoadVFX", 
    "_ShotPassionSystem__setupVFX", 
    "endShotPassion", 
    "getEffectGO", 
    "inBattleUpgradeCompleted", 
    "onMappingUnloaded", 
    "update", 
    "visualizeShotPassion"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__launch

- Kind: method
- Signature: (self, vehicleShotPassionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleShotPassionComponent"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__onEquipmentComponentUpdated

- Kind: method
- Signature: (self, _, vehicleID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "vehicleID", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupPostLoadVFX

- Kind: method
- Signature: (self, nodeGO, stage, appearance, nodeType, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "nodeGO", 
      "stage", 
      "appearance", 
      "nodeType", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupVFX

- Kind: method
- Signature: (self, nodeGO, queue, stage, appearance, nodeType, nodeAccess)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "nodeGO", 
      "queue", 
      "stage", 
      "appearance", 
      "nodeType", 
      "nodeAccess"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem.endShotPassion

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem.getEffectGO

- Kind: method
- Signature: (self, partGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partGO"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, shotPassionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotPassionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.ShotPassionSystem.visualizeShotPassion

- Kind: method
- Signature: (self, shotPassionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.ShotPassionSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotPassionComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/shot_passion.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.TankPartNames", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "partName", 
      "isAlive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.TankPartNames", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/tankStructure.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.UpgradeInProgressComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EQUIPMENT_NAME", 
    "_VehicleShotPassionComponent__MARKER_ID", 
    "_VehicleShotPassionComponent__TIMER_VIEW_ID", 
    "_getDuration", 
    "_updateTimer", 
    "getInfo", 
    "set_stage"
  ], 
  "bases": [
    "VehicleAbilityBaseComponent.VehicleAbilityBaseComponent"
  ]
}

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent._getDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleShotPassionComponent.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent._updateTimer

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleShotPassionComponent.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent.getInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleShotPassionComponent.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.VehicleShotPassionComponent.set_stage

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.shot_passion.VehicleShotPassionComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/VehicleShotPassionComponent.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.getEffectSuffixForGunLength

- Kind: function
- Signature: (rangeMap, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rangeMap", 
      "appearance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/common.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.loadAppearancePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "prefab", 
      "appearance", 
      "postLoadCallback", 
      "removeOnDeath"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.shot_passion.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- battle_royale.abilities.shot_passion.BattleRoyaleEquipments — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.shot_passion.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.shot_passion.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.shot_passion.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.shot_passion.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.shot_passion.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.EventsSubscriber — DECLARES_METHOD → battle_royale.abilities.shot_passion.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- battle_royale.abilities.shot_passion.EventsSubscriber — DECLARES_METHOD → battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.EventsSubscriber — DECLARES_METHOD → battle_royale.abilities.shot_passion.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.EventsSubscriber — DECLARES_METHOD → battle_royale.abilities.shot_passion.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- battle_royale.abilities.shot_passion.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.shot_passion.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.shot_passion.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.shot_passion.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.shot_passion.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.shot_passion.ShotPassionComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.ShotPassionNodeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__launch (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__onEquipmentComponentUpdated (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupPostLoadVFX (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem._ShotPassionSystem__setupVFX (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem.endShotPassion (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem.getEffectGO (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem.onMappingUnloaded (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem.update (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — DECLARES_METHOD → battle_royale.abilities.shot_passion.ShotPassionSystem.visualizeShotPassion (Runtime class dictionary)
- battle_royale.abilities.shot_passion.ShotPassionSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.shot_passion.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.TankPartNames — DECLARES_METHOD → battle_royale.abilities.shot_passion.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- battle_royale.abilities.shot_passion.TankPartNames — DECLARES_METHOD → battle_royale.abilities.shot_passion.TankPartNames.getIdx (Runtime class dictionary)
- battle_royale.abilities.shot_passion.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.UpgradeInProgressComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent — DECLARES_METHOD → battle_royale.abilities.shot_passion.VehicleShotPassionComponent._getDuration (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent — DECLARES_METHOD → battle_royale.abilities.shot_passion.VehicleShotPassionComponent._updateTimer (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent — DECLARES_METHOD → battle_royale.abilities.shot_passion.VehicleShotPassionComponent.getInfo (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent — DECLARES_METHOD → battle_royale.abilities.shot_passion.VehicleShotPassionComponent.set_stage (Runtime class dictionary)
- battle_royale.abilities.shot_passion.VehicleShotPassionComponent — INHERITS → VehicleAbilityBaseComponent.VehicleAbilityBaseComponent (Runtime class __bases__)
- battle_royale.abilities.shot_passion — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.abilities.shot_passion — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.shot_passion — IMPORTS → GenericComponents (Runtime module namespace reference)
- battle_royale.abilities.shot_passion — IMPORTS → Math (Runtime module namespace reference)
- battle_royale.abilities.shot_passion — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.shot_passion — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.shot_passion — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:53Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 80 relationships.
