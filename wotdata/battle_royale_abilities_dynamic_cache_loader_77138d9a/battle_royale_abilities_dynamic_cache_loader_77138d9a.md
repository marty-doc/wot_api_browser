# battle_royale.abilities.dynamic_cache_loader runtime API

- Module: battle_royale.abilities.dynamic_cache_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:52Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### battle_royale.abilities.dynamic_cache_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "DynamicObjectsCacheLoader", 
    "DynamicObjectsCacheLoaderSystem", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "IS_CLIENT", 
    "Math", 
    "NetworkComponents", 
    "ResMgr", 
    "Vehicle", 
    "_getPlayerVehicleImpl", 
    "_getTrapOrRepairPointDescr", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "division", 
    "effectsFromSection", 
    "logging", 
    "makeCallbackWeak", 
    "vehicles"
  ]
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_DynamicObjectsCacheLoader__getEffectConfig", 
    "_DynamicObjectsCacheLoader__onResourceLoaded", 
    "_onUpdateObservedVehicleData", 
    "activate", 
    "deactivate", 
    "guiSessionProvider"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__getEffectConfig

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__onResourceLoaded

- Kind: method
- Signature: (self, effectP, position, scaleRatio, pointDescr, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "effectP", 
      "position", 
      "scaleRatio", 
      "pointDescr", 
      "resourceRefs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DynamicObjectsCacheActivated", 
    "DynamicObjectsCacheDeactivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider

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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider"
}

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider", 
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

### battle_royale.abilities.dynamic_cache_loader.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### battle_royale.abilities.dynamic_cache_loader._getPlayerVehicleImpl

- Kind: function
- Signature: (who)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "who"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader._getTrapOrRepairPointDescr

- Kind: function
- Signature: (equipmentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "equipmentID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/abilities/dynamic_cache_loader.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### battle_royale.abilities.dynamic_cache_loader.effectsFromSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EffectsList.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.abilities.dynamic_cache_loader.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem.update (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoaderSystem — INHERITS → CGF.System (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__getEffectConfig (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._DynamicObjectsCacheLoader__onResourceLoaded (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader._onUpdateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.activate (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader.deactivate (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.DynamicObjectsCacheLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_METHOD → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.abilities.dynamic_cache_loader.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.abilities.dynamic_cache_loader — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → BigWorld (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → CGF (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → Math (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → NetworkComponents (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → ResMgr (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → Vehicle (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_royale.abilities.dynamic_cache_loader — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:52Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 59 relationships.
