# ls_dyn_object_cache runtime API

- Module: ls_dyn_object_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:49Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### ls_dyn_object_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CGF", 
    "DynObjectsBase", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "LSEffects", 
    "LSPrefabs", 
    "ResMgr", 
    "_LSDynObjects", 
    "absolute_import", 
    "dependency", 
    "getEffectSection", 
    "getPrefabPath", 
    "typing"
  ]
}

### ls_dyn_object_cache.DynObjectsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ls_dyn_object_cache.DynObjectsBase.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.DynObjectsBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.DynObjectsBase.getAimingCircleRestrictionEffect

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.DynObjectsBase.getHealPointEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.DynObjectsBase.getInspiringEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.DynObjectsBase.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.DynObjectsBase"
}

### ls_dyn_object_cache.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### ls_dyn_object_cache.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

### ls_dyn_object_cache.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

### ls_dyn_object_cache.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

### ls_dyn_object_cache.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleDynamicObjectsCache"
}

### ls_dyn_object_cache.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### ls_dyn_object_cache.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache.IBattleSessionProvider"
}

### ls_dyn_object_cache.LSEffects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "PHASE_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ls_dyn_object_cache.LSPrefabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BEAM_DAMAGE", 
    "BEAM_IDLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ls_dyn_object_cache._LSDynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LSDynObjects__readEffect", 
    "_LSDynObjects__readPrefab", 
    "clear", 
    "destroy", 
    "getEffectSection", 
    "getPrefab", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### ls_dyn_object_cache._LSDynObjects._LSDynObjects__readEffect

- Kind: method
- Signature: (dataSection, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects._LSDynObjects__readPrefab

- Kind: method
- Signature: (dataSection, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.getEffectSection

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.getPrefab

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache._LSDynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ls_dyn_object_cache._LSDynObjects"
}

### ls_dyn_object_cache.getEffectSection

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ls_dyn_object_cache.getPrefabPath

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ls_dyn_object_cache.DynObjectsBase — DECLARES_METHOD → ls_dyn_object_cache.DynObjectsBase.clear (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase — DECLARES_METHOD → ls_dyn_object_cache.DynObjectsBase.destroy (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase — DECLARES_METHOD → ls_dyn_object_cache.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase — DECLARES_METHOD → ls_dyn_object_cache.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase — DECLARES_METHOD → ls_dyn_object_cache.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase — DECLARES_METHOD → ls_dyn_object_cache.DynObjectsBase.init (Runtime class dictionary)
- ls_dyn_object_cache.DynObjectsBase — INHERITS → __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → ls_dyn_object_cache.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → ls_dyn_object_cache.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → ls_dyn_object_cache.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → ls_dyn_object_cache.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- ls_dyn_object_cache.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.exit (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.getCtx (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.start (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.stop (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_METHOD → ls_dyn_object_cache.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_PROPERTY → ls_dyn_object_cache.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_PROPERTY → ls_dyn_object_cache.IBattleSessionProvider.battleCache (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_PROPERTY → ls_dyn_object_cache.IBattleSessionProvider.dynamic (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_PROPERTY → ls_dyn_object_cache.IBattleSessionProvider.invitations (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_PROPERTY → ls_dyn_object_cache.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider — DECLARES_PROPERTY → ls_dyn_object_cache.IBattleSessionProvider.shared (Runtime property descriptor)
- ls_dyn_object_cache.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache.LSEffects — INHERITS → __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache.LSPrefabs — INHERITS → __builtin__.object (Runtime class __bases__)
- ls_dyn_object_cache._LSDynObjects — DECLARES_METHOD → ls_dyn_object_cache._LSDynObjects._LSDynObjects__readEffect (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects — DECLARES_METHOD → ls_dyn_object_cache._LSDynObjects._LSDynObjects__readPrefab (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects — DECLARES_METHOD → ls_dyn_object_cache._LSDynObjects.clear (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects — DECLARES_METHOD → ls_dyn_object_cache._LSDynObjects.destroy (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects — DECLARES_METHOD → ls_dyn_object_cache._LSDynObjects.getEffectSection (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects — DECLARES_METHOD → ls_dyn_object_cache._LSDynObjects.getPrefab (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects — DECLARES_METHOD → ls_dyn_object_cache._LSDynObjects.init (Runtime class dictionary)
- ls_dyn_object_cache._LSDynObjects — INHERITS → dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- ls_dyn_object_cache — IMPORTS → CGF (Runtime module namespace reference)
- ls_dyn_object_cache — IMPORTS → ResMgr (Runtime module namespace reference)
- ls_dyn_object_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- ls_dyn_object_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:49Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 62 relationships.
