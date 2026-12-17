# battle_royale.abilities.corroding_shot_preparing runtime API

- Module: battle_royale.abilities.corroding_shot_preparing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:51Z
- Symbols: 59
- Resources: 0

## Runtime symbols

### battle_royale.abilities.corroding_shot_preparing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "CorrodingShotPreparingComponent", 
    "CorrodingShotPreparingNodeComponent", 
    "CorrodingShotPreparingSystem", 
    "GenericComponents", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "List", 
    "UpgradeInProgressComponent", 
    "VehicleCorrodingShotPreparingComponent", 
    "_GUN_EFFECT_OFFSET", 
    "_GUN_LENGTH_RANGES", 
    "absolute_import", 
    "dependency", 
    "getEffectSuffixForGunLength", 
    "loadAppearancePrefab", 
    "math_utils", 
    "registerComponent", 
    "vehicles"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty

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

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty", 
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

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.ComponentProperty"
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "gunNode"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingNodeComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "effectPathTemplate", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BattleUpgradeDeactivated", 
    "Reactions", 
    "VehicleShotActivated", 
    "VehicleShotDeactivated", 
    "_CorrodingShotPreparingSystem__guiSessionProvider", 
    "_CorrodingShotPreparingSystem__launch", 
    "_CorrodingShotPreparingSystem__setupVFX", 
    "inBattleUpgradeCompleted", 
    "stopVisualizeAbility", 
    "update", 
    "visualizeAbility"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleAbilityComponent"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/corroding_shot_preparing.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX

- Kind: method
- Signature: (self, nodeGO, vehicle, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "nodeGO", 
      "vehicle", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/corroding_shot_preparing.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.inBattleUpgradeCompleted

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleAbilityComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/corroding_shot_preparing.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.stopVisualizeAbility

- Kind: method
- Signature: (self, gameObject, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameObject", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/corroding_shot_preparing.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/corroding_shot_preparing.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.visualizeAbility

- Kind: method
- Signature: (self, vehicleAbilityComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleAbilityComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/corroding_shot_preparing.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider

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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider"
}

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider", 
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

### battle_royale.abilities.corroding_shot_preparing.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.corroding_shot_preparing.List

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

### battle_royale.abilities.corroding_shot_preparing.UpgradeInProgressComponent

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

### battle_royale.abilities.corroding_shot_preparing.VehicleCorrodingShotPreparingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "EQUIPMENT_NAME"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### battle_royale.abilities.corroding_shot_preparing.getEffectSuffixForGunLength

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

### battle_royale.abilities.corroding_shot_preparing.loadAppearancePrefab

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

### battle_royale.abilities.corroding_shot_preparing.registerComponent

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

- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingNodeComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__launch (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem._CorrodingShotPreparingSystem__setupVFX (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.inBattleUpgradeCompleted (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.stopVisualizeAbility (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.update (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem.visualizeAbility (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.CorrodingShotPreparingSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.corroding_shot_preparing.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.UpgradeInProgressComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing.VehicleCorrodingShotPreparingComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → GenericComponents (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.corroding_shot_preparing — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:51Z | runtime_introspection | Read-only REPL inventory: 59 symbols and 60 relationships.
