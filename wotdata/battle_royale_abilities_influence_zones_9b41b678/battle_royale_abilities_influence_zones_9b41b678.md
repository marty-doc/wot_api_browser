# battle_royale.abilities.influence_zones runtime API

- Module: battle_royale.abilities.influence_zones
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:52Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### battle_royale.abilities.influence_zones

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AreaAbilityVisualizer", 
    "CGF", 
    "CombatMarker", 
    "CombatSelectedArea", 
    "ComponentProperty", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "InfluenceZone", 
    "InfluenceZoneEquipmentComponent", 
    "InfluenceZoneMultiVisualizer", 
    "InfluenceZoneTerrainArea", 
    "InfluenceZoneVisualizationSystem", 
    "List", 
    "Math", 
    "ZonePrefabLoader", 
    "absolute_import", 
    "dependency", 
    "math", 
    "math_utils", 
    "registerComponent", 
    "vehicles"
  ]
}

### battle_royale.abilities.influence_zones.AreaAbilityVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "areaTransform", 
    "domain", 
    "editorTitle", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.influence_zones.CombatMarker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "areaRadius", 
    "disappearanceRadius", 
    "distanceFieldColor", 
    "domain", 
    "editorTitle", 
    "group", 
    "offset", 
    "reverseDisappearing", 
    "shape"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.influence_zones.ComponentProperty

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

### battle_royale.abilities.influence_zones.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty", 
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

### battle_royale.abilities.influence_zones.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

### battle_royale.abilities.influence_zones.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

### battle_royale.abilities.influence_zones.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

### battle_royale.abilities.influence_zones.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.abilities.influence_zones.ComponentProperty"
}

### battle_royale.abilities.influence_zones.IBattleSessionProvider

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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

### battle_royale.abilities.influence_zones.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

### battle_royale.abilities.influence_zones.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

### battle_royale.abilities.influence_zones.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

### battle_royale.abilities.influence_zones.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

### battle_royale.abilities.influence_zones.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider"
}

### battle_royale.abilities.influence_zones.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.IBattleSessionProvider", 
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

### battle_royale.abilities.influence_zones.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.influence_zones.InfluenceZone

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "radius", 
    "setupEquipment", 
    "userVisible", 
    "zoneRadius", 
    "zonesCount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent.setupEquipment

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.InfluenceZoneMultiVisualizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "influencePrefab", 
    "rotateFromCenter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.influence_zones.InfluenceZoneTerrainArea

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "dropOffset", 
    "editorTitle", 
    "fullZoneVisual", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CUT_OFF_ANGLE", 
    "CUT_OFF_DISTANCE", 
    "InfluenceZoneActivated", 
    "Reactions", 
    "TerrainAreaActivated", 
    "TerrainAreaDeactivated", 
    "ZonePrefabLoaderActivated", 
    "ZonePrefabLoaderDeactivated", 
    "onInfluenceZoneSpawn", 
    "terrainAreaDestroy", 
    "terrainAreaInit", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.onInfluenceZoneSpawn

- Kind: method
- Signature: (self, influenceZone, go, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "influenceZone", 
      "go", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaDestroy

- Kind: method
- Signature: (self, terrainArea)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "terrainArea"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaInit

- Kind: method
- Signature: (self, transform, influenceZoneEquipment, terrainArea)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "transform", 
      "influenceZoneEquipment", 
      "terrainArea"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.List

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

### battle_royale.abilities.influence_zones.ZonePrefabLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALLY_MARKER_POSTFIX", 
    "ENEMY_MARKER_POSTFIX", 
    "_ZonePrefabLoader__getPrefabPath", 
    "_ZonePrefabLoader__guiSessionProvider", 
    "_ZonePrefabLoader__loadGameObject", 
    "_ZonePrefabLoader__multipositionSpawn", 
    "_ZonePrefabLoader__onUpdateObservedVehicleData", 
    "_ZonePrefabLoader__removeGameObject", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__getPrefabPath

- Kind: method
- Signature: (self, equipment, zoneTeamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "equipment", 
      "zoneTeamID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__loadGameObject

- Kind: method
- Signature: (self, prefabPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefabPath"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__multipositionSpawn

- Kind: method
- Signature: (self, rootUUID, spaceID, multivisualizer, influenceZone, equipment, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "rootUUID", 
      "spaceID", 
      "multivisualizer", 
      "influenceZone", 
      "equipment", 
      "_"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__onUpdateObservedVehicleData

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__removeGameObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.ZonePrefabLoader.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.ZonePrefabLoader.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.influence_zones.ZonePrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/influence_zones.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.influence_zones.registerComponent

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

- battle_royale.abilities.influence_zones.AreaAbilityVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.CombatMarker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.ComponentProperty — DECLARES_METHOD → battle_royale.abilities.influence_zones.ComponentProperty.applyIndex (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.ComponentProperty.index (Runtime property descriptor)
- battle_royale.abilities.influence_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.ComponentProperty.metadata (Runtime property descriptor)
- battle_royale.abilities.influence_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.ComponentProperty.name (Runtime property descriptor)
- battle_royale.abilities.influence_zones.ComponentProperty — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.ComponentProperty.ownerName (Runtime property descriptor)
- battle_royale.abilities.influence_zones.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.influence_zones.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.influence_zones.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.influence_zones.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent — DECLARES_METHOD → battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent.setupEquipment (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneEquipmentComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZoneMultiVisualizer — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZoneTerrainArea — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.onInfluenceZoneSpawn (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaDestroy (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.terrainAreaInit (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem — DECLARES_METHOD → battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem.update (Runtime class dictionary)
- battle_royale.abilities.influence_zones.InfluenceZoneVisualizationSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.influence_zones.InfluenceZone — INHERITS → BigWorld.Entity (Runtime class __bases__)
- battle_royale.abilities.influence_zones.List — INHERITS → __builtin__.list (Runtime class __bases__)
- battle_royale.abilities.influence_zones.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — DECLARES_METHOD → battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__getPrefabPath (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — DECLARES_METHOD → battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__loadGameObject (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — DECLARES_METHOD → battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__multipositionSpawn (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — DECLARES_METHOD → battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — DECLARES_METHOD → battle_royale.abilities.influence_zones.ZonePrefabLoader._ZonePrefabLoader__removeGameObject (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — DECLARES_METHOD → battle_royale.abilities.influence_zones.ZonePrefabLoader.activate (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — DECLARES_METHOD → battle_royale.abilities.influence_zones.ZonePrefabLoader.deactivate (Runtime class dictionary)
- battle_royale.abilities.influence_zones.ZonePrefabLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.influence_zones — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.influence_zones — IMPORTS → CombatSelectedArea (Runtime module namespace reference)
- battle_royale.abilities.influence_zones — IMPORTS → Math (Runtime module namespace reference)
- battle_royale.abilities.influence_zones — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.influence_zones — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.influence_zones — IMPORTS → math (Runtime module namespace reference)
- battle_royale.abilities.influence_zones — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:52Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 71 relationships.
