# battleground.loot_object runtime API

- Module: battleground.loot_object
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:02Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### battleground.loot_object

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "SteelHunterDynamicObjectsCachingManager", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "loadLootById", 
    "logging"
  ]
}

### battleground.loot_object.IBattleDynamicObjectsCache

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

### battleground.loot_object.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

### battleground.loot_object.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

### battleground.loot_object.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

### battleground.loot_object.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleDynamicObjectsCache"
}

### battleground.loot_object.IBattleSessionProvider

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

### battleground.loot_object.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.IBattleSessionProvider"
}

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SteelHunterDynamicObjectsCachingManager__cachePrefabs", 
    "_SteelHunterDynamicObjectsCachingManager__dynamicObjectsCache", 
    "_SteelHunterDynamicObjectsCachingManager__getConfig", 
    "activate", 
    "deactivate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__cachePrefabs

- Kind: method
- Signature: (self, lootDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

### battleground.loot_object.SteelHunterDynamicObjectsCachingManager.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.loot_object.SteelHunterDynamicObjectsCachingManager"
}

### battleground.loot_object._logger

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

### battleground.loot_object.loadLootById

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

- battleground.loot_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_object.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_object.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_object.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache — DECLARES_METHOD → battleground.loot_object.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- battleground.loot_object.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_METHOD → battleground.loot_object.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.loot_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_object.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_object.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_object.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_object.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_object.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider — DECLARES_PROPERTY → battleground.loot_object.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.loot_object.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager — DECLARES_METHOD → battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__cachePrefabs (Runtime class dictionary)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager — DECLARES_METHOD → battleground.loot_object.SteelHunterDynamicObjectsCachingManager._SteelHunterDynamicObjectsCachingManager__getConfig (Runtime class dictionary)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager — DECLARES_METHOD → battleground.loot_object.SteelHunterDynamicObjectsCachingManager.activate (Runtime class dictionary)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager — DECLARES_METHOD → battleground.loot_object.SteelHunterDynamicObjectsCachingManager.deactivate (Runtime class dictionary)
- battleground.loot_object.SteelHunterDynamicObjectsCachingManager — INHERITS → CGF.System (Runtime class __bases__)
- battleground.loot_object — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battleground.loot_object — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.loot_object — IMPORTS → CGF (Runtime module namespace reference)
- battleground.loot_object — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battleground.loot_object — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:16Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 51 relationships.
