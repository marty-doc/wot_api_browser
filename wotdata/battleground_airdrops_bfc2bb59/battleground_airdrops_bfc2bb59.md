# battleground.airdrops runtime API

- Module: battleground.airdrops
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:15Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### battleground.airdrops

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AirdropType", 
    "Airdrops", 
    "AirdropsComponent", 
    "BotAirdrop", 
    "ClientArenaComponent", 
    "IBattleSessionProvider", 
    "PlaneLootAirdrop", 
    "absolute_import", 
    "dependency"
  ]
}

### battleground.airdrops.AirdropType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOT", 
    "BOT_CLING", 
    "LOOT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.airdrops.Airdrops

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Airdrops__sessionProvider", 
    "scheduleBot", 
    "scheduleLoot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.airdrops.Airdrops.scheduleBot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.Airdrops"
}

### battleground.airdrops.Airdrops.scheduleLoot

- Kind: method
- Signature: (self, dropID, position, serverTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.Airdrops"
}

### battleground.airdrops.AirdropsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "battleground.airdrops.Airdrops"
  ]
}

### battleground.airdrops.BotAirdrop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ALTITUDE_CORRECTING", 
    "END_ANIMATION_TIME_CORRECTING", 
    "TYPE_TO_EQUIPMENT", 
    "_BotAirdrop__createDeliveryEffect", 
    "_BotAirdrop__createMarkerArea", 
    "_BotAirdrop__deliveryEffect", 
    "_BotAirdrop__deliveryPosition", 
    "_BotAirdrop__deliveryTime", 
    "_BotAirdrop__dynamicObjectsCache", 
    "_BotAirdrop__getEffect", 
    "_BotAirdrop__getEquipmentDescr", 
    "_BotAirdrop__markerArea", 
    "_BotAirdrop__on3dEffectLoaded", 
    "_BotAirdrop__onDeliverEffectLoaded", 
    "_BotAirdrop__onReplayTimeWarpStart", 
    "_BotAirdrop__plannedAnimDuration", 
    "_BotAirdrop__removeDeliveryEffect", 
    "_BotAirdrop__removeMarkerArea", 
    "_BotAirdrop__sessionProvider", 
    "_BotAirdrop__teamID", 
    "_BotAirdrop__yawAxis", 
    "destroy", 
    "owner", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

### battleground.airdrops.BotAirdrop._BotAirdrop__createDeliveryEffect

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__createMarkerArea

- Kind: method
- Signature: (self, config, equipmentDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__getEffect

- Kind: method
- Signature: (self, effects)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__getEquipmentDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__on3dEffectLoaded

- Kind: method
- Signature: (self, equipmentDescr, effectP, position, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__onDeliverEffectLoaded

- Kind: method
- Signature: (self, effectP, position, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__onReplayTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__removeDeliveryEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop._BotAirdrop__removeMarkerArea

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.BotAirdrop.start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.BotAirdrop"
}

### battleground.airdrops.ClientArenaComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

### battleground.airdrops.ClientArenaComponent.addSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

### battleground.airdrops.ClientArenaComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

### battleground.airdrops.ClientArenaComponent.getSyncDataObjectData

- Kind: method
- Signature: (self, syncDataObjectType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

### battleground.airdrops.ClientArenaComponent.removeSyncDataCallback

- Kind: method
- Signature: (self, syncDataObjectType, key, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

### battleground.airdrops.ClientArenaComponent.update

- Kind: method
- Signature: (self, updateType, argStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.ClientArenaComponent"
}

### battleground.airdrops.IBattleSessionProvider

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

### battleground.airdrops.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.IBattleSessionProvider"
}

### battleground.airdrops.PlaneLootAirdrop

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DESCEND_TIME", 
    "DROP_ALTITUDE", 
    "FLY_TIME_AFTER_DROP", 
    "FLY_TIME_BEFORE_DROP", 
    "POST_DELIVERY_CARGO_LIFETIME", 
    "_PlaneLootAirdrop__dropCrate", 
    "_PlaneLootAirdrop__dynamicObjectsCache", 
    "_PlaneLootAirdrop__killCargo", 
    "_PlaneLootAirdrop__launchPlane", 
    "_PlaneLootAirdrop__onCargoLoad", 
    "_PlaneLootAirdrop__processFlightEnd", 
    "_PlaneLootAirdrop__sessionProvider", 
    "destroy", 
    "domain", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "battleground.iself_assembler.ISelfAssembler"
  ]
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__killCargo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad

- Kind: method
- Signature: (self, cargo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

### battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

### battleground.airdrops.PlaneLootAirdrop.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

### battleground.airdrops.PlaneLootAirdrop.start

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.airdrops.PlaneLootAirdrop"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battleground.airdrops.AirdropType — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.airdrops.AirdropsComponent — INHERITS → arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- battleground.airdrops.AirdropsComponent — INHERITS → battleground.airdrops.Airdrops (Runtime class __bases__)
- battleground.airdrops.Airdrops — DECLARES_METHOD → battleground.airdrops.Airdrops.scheduleBot (Runtime class dictionary)
- battleground.airdrops.Airdrops — DECLARES_METHOD → battleground.airdrops.Airdrops.scheduleLoot (Runtime class dictionary)
- battleground.airdrops.Airdrops — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__createDeliveryEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__createMarkerArea (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__getEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__getEquipmentDescr (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__on3dEffectLoaded (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__onDeliverEffectLoaded (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__onReplayTimeWarpStart (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__removeDeliveryEffect (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop._BotAirdrop__removeMarkerArea (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop.destroy (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — DECLARES_METHOD → battleground.airdrops.BotAirdrop.start (Runtime class dictionary)
- battleground.airdrops.BotAirdrop — INHERITS → battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.airdrops.BotAirdrop — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.destroy (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — DECLARES_METHOD → battleground.airdrops.ClientArenaComponent.update (Runtime class dictionary)
- battleground.airdrops.ClientArenaComponent — INHERITS → components_base.component.Component (Runtime class __bases__)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.exit (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.start (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.stop (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_METHOD → battleground.airdrops.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.invitations (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — DECLARES_PROPERTY → battleground.airdrops.IBattleSessionProvider.shared (Runtime property descriptor)
- battleground.airdrops.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__dropCrate (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__killCargo (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__launchPlane (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__onCargoLoad (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop._PlaneLootAirdrop__processFlightEnd (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop.destroy (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — DECLARES_METHOD → battleground.airdrops.PlaneLootAirdrop.start (Runtime class dictionary)
- battleground.airdrops.PlaneLootAirdrop — INHERITS → battleground.iself_assembler.ISelfAssembler (Runtime class __bases__)
- battleground.airdrops.PlaneLootAirdrop — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- battleground.airdrops — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:15Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 71 relationships.
