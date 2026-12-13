# PoiComponent runtime API

- Module: PoiComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:20Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### PoiComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CGF", 
    "DynamicScriptComponent", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "List", 
    "Math", 
    "PoiComponent", 
    "PoiStateComponent", 
    "PoiStatus", 
    "PoiType", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "fixed_dict", 
    "logging", 
    "typing", 
    "weakref"
  ]
}

### PoiComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### PoiComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.DynamicScriptComponent"
}

### PoiComponent.IBattleDynamicObjectsCache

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

### PoiComponent.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

### PoiComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

### PoiComponent.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

### PoiComponent.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleDynamicObjectsCache"
}

### PoiComponent.IBattleSessionProvider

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

### PoiComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.IBattleSessionProvider"
}

### PoiComponent.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### PoiComponent.PoiComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PoiComponent__createVisual", 
    "_PoiComponent__getStatus", 
    "_PoiComponent__onPrefabLoaded", 
    "_PoiComponent__removeVisual", 
    "_PoiComponent__updateRadius", 
    "_onAvatarReady", 
    "_poiVisualConfig", 
    "onDestroy", 
    "set_invader", 
    "set_progress", 
    "set_status"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### PoiComponent.PoiComponent._PoiComponent__createVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent._PoiComponent__getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent._PoiComponent__onPrefabLoaded

- Kind: method
- Signature: (self, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent._PoiComponent__removeVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent._PoiComponent__updateRadius

- Kind: method
- Signature: (self, root, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent._poiVisualConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent.set_invader

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent.set_progress

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiComponent.set_status

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiComponent"
}

### PoiComponent.PoiStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_invader", 
    "_progress", 
    "_status", 
    "_updatedFields", 
    "id", 
    "invader", 
    "progress", 
    "resetUpdatedFields", 
    "status", 
    "type", 
    "updatedFields"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PoiComponent.PoiStateComponent.invader

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

### PoiComponent.PoiStateComponent.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

### PoiComponent.PoiStateComponent.resetUpdatedFields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PoiComponent.PoiStateComponent"
}

### PoiComponent.PoiStateComponent.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

### PoiComponent.PoiStateComponent.updatedFields

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PoiComponent.PoiStateComponent"
}

### PoiComponent.PoiStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE", 
    "CAPTURING", 
    "COOLDOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### PoiComponent.PoiType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ARTILLERY", 
    "ILLUMINATION_FLARE", 
    "RECON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### PoiComponent._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- PoiComponent.DynamicScriptComponent — DECLARES_METHOD → PoiComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent — DECLARES_METHOD → PoiComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent — DECLARES_METHOD → PoiComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent — DECLARES_METHOD → PoiComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- PoiComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent — DECLARES_PROPERTY → PoiComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- PoiComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PoiComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → PoiComponent.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- PoiComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → PoiComponent.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- PoiComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → PoiComponent.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- PoiComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → PoiComponent.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- PoiComponent.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.start (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_METHOD → PoiComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- PoiComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider — DECLARES_PROPERTY → PoiComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- PoiComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- PoiComponent.List — INHERITS → __builtin__.list (Runtime class __bases__)
- PoiComponent.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent._PoiComponent__createVisual (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent._PoiComponent__getStatus (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent._PoiComponent__onPrefabLoaded (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent._PoiComponent__removeVisual (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent._PoiComponent__updateRadius (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent._onAvatarReady (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent.onDestroy (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent.set_invader (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent.set_progress (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_METHOD → PoiComponent.PoiComponent.set_status (Runtime class dictionary)
- PoiComponent.PoiComponent — DECLARES_PROPERTY → PoiComponent.PoiComponent._poiVisualConfig (Runtime property descriptor)
- PoiComponent.PoiComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- PoiComponent.PoiStateComponent — DECLARES_METHOD → PoiComponent.PoiStateComponent.resetUpdatedFields (Runtime class dictionary)
- PoiComponent.PoiStateComponent — DECLARES_PROPERTY → PoiComponent.PoiStateComponent.invader (Runtime property descriptor)
- PoiComponent.PoiStateComponent — DECLARES_PROPERTY → PoiComponent.PoiStateComponent.progress (Runtime property descriptor)
- PoiComponent.PoiStateComponent — DECLARES_PROPERTY → PoiComponent.PoiStateComponent.status (Runtime property descriptor)
- PoiComponent.PoiStateComponent — DECLARES_PROPERTY → PoiComponent.PoiStateComponent.updatedFields (Runtime property descriptor)
- PoiComponent.PoiStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PoiComponent.PoiStatus — INHERITS → enum.IntEnum (Runtime class __bases__)
- PoiComponent.PoiType — INHERITS → enum.IntEnum (Runtime class __bases__)
- PoiComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- PoiComponent — IMPORTS → CGF (Runtime module namespace reference)
- PoiComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- PoiComponent — IMPORTS → Math (Runtime module namespace reference)
- PoiComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- PoiComponent — IMPORTS → helpers.fixed_dict (Runtime module namespace reference)
- PoiComponent — IMPORTS → logging (Runtime module namespace reference)
- PoiComponent — IMPORTS → typing (Runtime module namespace reference)
- PoiComponent — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:20Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 81 relationships.
