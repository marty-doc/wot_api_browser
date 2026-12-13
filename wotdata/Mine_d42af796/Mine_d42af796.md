# Mine runtime API

- Module: Mine
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:39Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### Mine

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BREvents", 
    "BigWorld", 
    "CGF", 
    "CallbackDelayer", 
    "DETONATION_TIMER_SPEEDUP_TIME", 
    "EntityWorldObject", 
    "IBattleSessionProvider", 
    "Mine", 
    "MineField", 
    "MineFieldSystem", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_playerEvents", 
    "getEquipmentById", 
    "loadMines", 
    "logging", 
    "typing"
  ]
}

### Mine.BREvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "AIRDROP_SPAWNED", 
    "AIRSTRIKE_AFFECTS", 
    "BATTLE_DEFEAT", 
    "BATTLE_STARTED", 
    "BATTLE_SUMMARY_SHOW", 
    "BATTLE_WIN", 
    "BERSERKER_ACTIVATION", 
    "BERSERKER_DEACTIVATION", 
    "BERSERKER_PULSE_RED", 
    "BR_CLING_BRANDER_DESTROYED", 
    "BR_FIRE_CIRCLE_ENTERED", 
    "BR_FIRE_CIRCLE_LEFT", 
    "BR_RESULT_PROGRESS_BAR_STOP", 
    "BR_SHOT_PASSION_AFFECT", 
    "BR_SHOT_PASSION_AFFECT_OFF", 
    "BR_SMOKE_DAMGE_AREA_ENTER", 
    "BR_SMOKE_DAMGE_AREA_EXIT", 
    "CHARGE_REVIVAL", 
    "DEATHZONE_ENTER", 
    "DEATHZONE_EXIT", 
    "ENEMY_KILLED", 
    "EQUIPMENT_ACTIVATED", 
    "EQUIPMENT_DEACTIVATED", 
    "EQUIPMENT_PREPARING", 
    "HEAL_POINT_ENTER", 
    "HEAL_POINT_EXIT", 
    "INSTALL_MODULE", 
    "INSTALL_MODULE_CHASSIS", 
    "INSTALL_MODULE_HULL", 
    "KAMIKAZE_DETECTED", 
    "KAMIKAZE_HITS_TARGET", 
    "KAMIKAZE_TARGET_LOST", 
    "LEVEL_UP", 
    "LEVEL_UP_MAX", 
    "LOOT_PICKUP_DONE", 
    "LOOT_PICKUP_START", 
    "LOOT_PICKUP_STOP", 
    "MINEFIELD_ACTIVATION", 
    "MINEFIELD_HIT_TARGET", 
    "MINEFIELD_TIMER", 
    "MINEFIELD_TIMER_RTPC", 
    "MINEFIELD_TIMER_STOP", 
    "PHASE_MIDDLE", 
    "PLATOON_REVIVAL_POSSIBLE", 
    "PLATOON_REVIVAL_POSSIBLE_SOON", 
    "PLAYER_LEVEL_MIDDLE", 
    "RADAR_ACTIVATED", 
    "RADAR_ACTIVATED_SQUAD", 
    "REBORN", 
    "REPAIR_POINT_ENTER", 
    "REPAIR_POINT_EXIT", 
    "REVIVAL_EXPIRE_SOON", 
    "REVIVAL_IMPOSSIBLE", 
    "SOLO_ENEMIES_AMOUNT", 
    "SPAWN_ALLY", 
    "SPAWN_MINE", 
    "SPAWN_TIMER", 
    "SPAWN_TIMER_WARNING", 
    "SQUAD_ENEMIES_AMOUNT", 
    "TRAP_POINT_ENTER", 
    "TRAP_POINT_EXIT", 
    "UPGRADE_PANEL_HIDE", 
    "UPGRADE_PANEL_SHOW", 
    "VEH_CONFIGURATOR_HIDE", 
    "VEH_CONFIGURATOR_SHOW", 
    "getSoundObject", 
    "playSound", 
    "playSoundPos"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Mine.BREvents.getSoundObject

- Kind: method
- Signature: (name, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.BREvents"
}

### Mine.BREvents.playSound

- Kind: method
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.BREvents"
}

### Mine.BREvents.playSoundPos

- Kind: method
- Signature: (eventName, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.BREvents"
}

### Mine.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### Mine.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.CallbackDelayer"
}

### Mine.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.CallbackDelayer"
}

### Mine.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.CallbackDelayer"
}

### Mine.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.CallbackDelayer"
}

### Mine.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.CallbackDelayer"
}

### Mine.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.CallbackDelayer"
}

### Mine.DETONATION_TIMER_SPEEDUP_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### Mine.EntityWorldObject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_loadWorldObject", 
    "_registerWorldObject", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### Mine.EntityWorldObject._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.EntityWorldObject"
}

### Mine.EntityWorldObject._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.EntityWorldObject"
}

### Mine.EntityWorldObject.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.EntityWorldObject"
}

### Mine.EntityWorldObject.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.EntityWorldObject"
}

### Mine.IBattleSessionProvider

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

### Mine.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.IBattleSessionProvider"
}

### Mine.Mine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_Mine__onAvatarReady", 
    "_Mine__onObservedVehicleChanged", 
    "_loadWorldObject", 
    "_registerWorldObject", 
    "battleSession", 
    "fieldID", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_isDetonated", 
    "tick"
  ], 
  "bases": [
    "entity_world_object.EntityWorldObject"
  ]
}

### Mine.Mine._Mine__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.Mine._Mine__onObservedVehicleChanged

- Kind: method
- Signature: (self, observedVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.Mine._loadWorldObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.Mine._registerWorldObject

- Kind: method
- Signature: (self, worldObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.fieldID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.Mine"
}

### Mine.Mine.onEnterWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.set_isDetonated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.Mine.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.Mine"
}

### Mine.MineField

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_MineField__setRTPC", 
    "_MineField__soundObjectName", 
    "_MineField__startTimerSound", 
    "_MineField__timeTillDetonation", 
    "addMine", 
    "destroy", 
    "hasMines", 
    "removeMine"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### Mine.MineField._MineField__setRTPC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineField"
}

### Mine.MineField._MineField__soundObjectName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.MineField"
}

### Mine.MineField._MineField__startTimerSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineField"
}

### Mine.MineField._MineField__timeTillDetonation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.MineField"
}

### Mine.MineField.addMine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineField"
}

### Mine.MineField.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineField"
}

### Mine.MineField.hasMines

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Mine.MineField"
}

### Mine.MineField.removeMine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineField"
}

### Mine.MineFieldSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MineActivated", 
    "MineIterate", 
    "Reactions", 
    "commonUpdate", 
    "destroy", 
    "onMineAdded", 
    "onMineRemoved", 
    "periodUpdate"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### Mine.MineFieldSystem.commonUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineFieldSystem"
}

### Mine.MineFieldSystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineFieldSystem"
}

### Mine.MineFieldSystem.onMineAdded

- Kind: method
- Signature: (self, mine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineFieldSystem"
}

### Mine.MineFieldSystem.onMineRemoved

- Kind: method
- Signature: (self, mine)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineFieldSystem"
}

### Mine.MineFieldSystem.periodUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Mine.MineFieldSystem"
}

### Mine._logger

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

### Mine.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### Mine.getEquipmentById

- Kind: function
- Signature: (equipmentId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Mine.loadMines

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

- Mine.BREvents — DECLARES_METHOD → Mine.BREvents.getSoundObject (Runtime class dictionary)
- Mine.BREvents — DECLARES_METHOD → Mine.BREvents.playSound (Runtime class dictionary)
- Mine.BREvents — DECLARES_METHOD → Mine.BREvents.playSoundPos (Runtime class dictionary)
- Mine.BREvents — INHERITS → __builtin__.object (Runtime class __bases__)
- Mine.CallbackDelayer — DECLARES_METHOD → Mine.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- Mine.CallbackDelayer — DECLARES_METHOD → Mine.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- Mine.CallbackDelayer — DECLARES_METHOD → Mine.CallbackDelayer.delayCallback (Runtime class dictionary)
- Mine.CallbackDelayer — DECLARES_METHOD → Mine.CallbackDelayer.destroy (Runtime class dictionary)
- Mine.CallbackDelayer — DECLARES_METHOD → Mine.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- Mine.CallbackDelayer — DECLARES_METHOD → Mine.CallbackDelayer.stopCallback (Runtime class dictionary)
- Mine.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- Mine.EntityWorldObject — DECLARES_METHOD → Mine.EntityWorldObject._loadWorldObject (Runtime class dictionary)
- Mine.EntityWorldObject — DECLARES_METHOD → Mine.EntityWorldObject._registerWorldObject (Runtime class dictionary)
- Mine.EntityWorldObject — DECLARES_METHOD → Mine.EntityWorldObject.onEnterWorld (Runtime class dictionary)
- Mine.EntityWorldObject — DECLARES_METHOD → Mine.EntityWorldObject.onLeaveWorld (Runtime class dictionary)
- Mine.EntityWorldObject — INHERITS → BigWorld.Entity (Runtime class __bases__)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.exit (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.getCtx (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.start (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.stop (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_METHOD → Mine.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- Mine.IBattleSessionProvider — DECLARES_PROPERTY → Mine.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- Mine.IBattleSessionProvider — DECLARES_PROPERTY → Mine.IBattleSessionProvider.battleCache (Runtime property descriptor)
- Mine.IBattleSessionProvider — DECLARES_PROPERTY → Mine.IBattleSessionProvider.dynamic (Runtime property descriptor)
- Mine.IBattleSessionProvider — DECLARES_PROPERTY → Mine.IBattleSessionProvider.invitations (Runtime property descriptor)
- Mine.IBattleSessionProvider — DECLARES_PROPERTY → Mine.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- Mine.IBattleSessionProvider — DECLARES_PROPERTY → Mine.IBattleSessionProvider.shared (Runtime property descriptor)
- Mine.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- Mine.MineFieldSystem — DECLARES_METHOD → Mine.MineFieldSystem.commonUpdate (Runtime class dictionary)
- Mine.MineFieldSystem — DECLARES_METHOD → Mine.MineFieldSystem.destroy (Runtime class dictionary)
- Mine.MineFieldSystem — DECLARES_METHOD → Mine.MineFieldSystem.onMineAdded (Runtime class dictionary)
- Mine.MineFieldSystem — DECLARES_METHOD → Mine.MineFieldSystem.onMineRemoved (Runtime class dictionary)
- Mine.MineFieldSystem — DECLARES_METHOD → Mine.MineFieldSystem.periodUpdate (Runtime class dictionary)
- Mine.MineFieldSystem — INHERITS → CGF.System (Runtime class __bases__)
- Mine.MineField — DECLARES_METHOD → Mine.MineField._MineField__setRTPC (Runtime class dictionary)
- Mine.MineField — DECLARES_METHOD → Mine.MineField._MineField__startTimerSound (Runtime class dictionary)
- Mine.MineField — DECLARES_METHOD → Mine.MineField.addMine (Runtime class dictionary)
- Mine.MineField — DECLARES_METHOD → Mine.MineField.destroy (Runtime class dictionary)
- Mine.MineField — DECLARES_METHOD → Mine.MineField.removeMine (Runtime class dictionary)
- Mine.MineField — DECLARES_PROPERTY → Mine.MineField._MineField__soundObjectName (Runtime property descriptor)
- Mine.MineField — DECLARES_PROPERTY → Mine.MineField._MineField__timeTillDetonation (Runtime property descriptor)
- Mine.MineField — DECLARES_PROPERTY → Mine.MineField.hasMines (Runtime property descriptor)
- Mine.MineField — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- Mine.Mine — DECLARES_METHOD → Mine.Mine._Mine__onAvatarReady (Runtime class dictionary)
- Mine.Mine — DECLARES_METHOD → Mine.Mine._Mine__onObservedVehicleChanged (Runtime class dictionary)
- Mine.Mine — DECLARES_METHOD → Mine.Mine._loadWorldObject (Runtime class dictionary)
- Mine.Mine — DECLARES_METHOD → Mine.Mine._registerWorldObject (Runtime class dictionary)
- Mine.Mine — DECLARES_METHOD → Mine.Mine.onEnterWorld (Runtime class dictionary)
- Mine.Mine — DECLARES_METHOD → Mine.Mine.onLeaveWorld (Runtime class dictionary)
- Mine.Mine — DECLARES_METHOD → Mine.Mine.set_isDetonated (Runtime class dictionary)
- Mine.Mine — DECLARES_METHOD → Mine.Mine.tick (Runtime class dictionary)
- Mine.Mine — DECLARES_PROPERTY → Mine.Mine.fieldID (Runtime property descriptor)
- Mine.Mine — INHERITS → entity_world_object.EntityWorldObject (Runtime class __bases__)
- Mine — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- Mine — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- Mine — IMPORTS → BigWorld (Runtime module namespace reference)
- Mine — IMPORTS → CGF (Runtime module namespace reference)
- Mine — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- Mine — IMPORTS → helpers.dependency (Runtime module namespace reference)
- Mine — IMPORTS → logging (Runtime module namespace reference)
- Mine — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:39Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 85 relationships.
