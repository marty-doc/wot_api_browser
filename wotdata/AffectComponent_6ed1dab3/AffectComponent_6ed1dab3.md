# AffectComponent runtime API

- Module: AffectComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:06Z
- Symbols: 68
- Resources: 0

## Runtime symbols

### AffectComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "AffectComponent", 
    "AffectComponentsSystem", 
    "BREvents", 
    "BigWorld", 
    "CGF", 
    "FireCircleAffectComponent", 
    "GenericComponents", 
    "IBattleDynamicObjectsCache", 
    "IBattleSessionProvider", 
    "RepairAffectComponent", 
    "TrapAffectComponent", 
    "_DAMAGE_OVER_TIME_ZONE_", 
    "_FIRE_CIRCLE_ZONE_", 
    "_HEAL_OVER_TIME_ZONE_", 
    "_ZONE_ACTIVATE_EVENT_", 
    "_ZONE_DEACTIVATE_EVENT_", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getEffectConfig", 
    "getInfluenceZoneType", 
    "logging", 
    "nextTick"
  ]
}

### AffectComponent.AffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_AffectComponent__guiSessionProvider", 
    "_activateSoundEvent", 
    "_createParticles", 
    "_deactivateSoundEvent", 
    "_onUpdateObservedVehicleData", 
    "_onVehicleKilled", 
    "_removeParticles", 
    "activate", 
    "deactivate", 
    "getVehicleConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AffectComponent.AffectComponent._activateSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent._createParticles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent._deactivateSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent._onUpdateObservedVehicleData

- Kind: method
- Signature: (self, vehicleID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent._onVehicleKilled

- Kind: method
- Signature: (self, targetID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent._removeParticles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponent.getVehicleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponent"
}

### AffectComponent.AffectComponentsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "FireCircleActivated", 
    "FireCircleDeactivated", 
    "Reactions", 
    "RepairActivated", 
    "RepairDeactivated", 
    "TrapActivated", 
    "TrapDeactivated", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### AffectComponent.AffectComponentsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.AffectComponentsSystem"
}

### AffectComponent.BREvents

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

### AffectComponent.BREvents.getSoundObject

- Kind: method
- Signature: (name, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.BREvents"
}

### AffectComponent.BREvents.playSound

- Kind: method
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.BREvents"
}

### AffectComponent.BREvents.playSoundPos

- Kind: method
- Signature: (eventName, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.BREvents"
}

### AffectComponent.FireCircleAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### AffectComponent.IBattleDynamicObjectsCache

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

### AffectComponent.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

### AffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

### AffectComponent.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

### AffectComponent.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleDynamicObjectsCache"
}

### AffectComponent.IBattleSessionProvider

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

### AffectComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AffectComponent.IBattleSessionProvider"
}

### AffectComponent.RepairAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RepairAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### AffectComponent.TrapAffectComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TrapAffectComponent__guiSessionProvider"
  ], 
  "bases": [
    "AffectComponent.AffectComponent"
  ]
}

### AffectComponent._DAMAGE_OVER_TIME_ZONE_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AffectComponent._FIRE_CIRCLE_ZONE_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AffectComponent._HEAL_OVER_TIME_ZONE_

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AffectComponent._logger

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

### AffectComponent.getEffectConfig

- Kind: function
- Signature: (influenceZoneType, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AffectComponent.getInfluenceZoneType

- Kind: function
- Signature: (pointDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AffectComponent.nextTick

- Kind: function
- Signature: (func)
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

- AffectComponent.AffectComponentsSystem — DECLARES_METHOD → AffectComponent.AffectComponentsSystem.update (Runtime class dictionary)
- AffectComponent.AffectComponentsSystem — INHERITS → CGF.System (Runtime class __bases__)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._activateSoundEvent (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._createParticles (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._deactivateSoundEvent (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._onUpdateObservedVehicleData (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._onVehicleKilled (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent._removeParticles (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent.activate (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent.deactivate (Runtime class dictionary)
- AffectComponent.AffectComponent — DECLARES_METHOD → AffectComponent.AffectComponent.getVehicleConfig (Runtime class dictionary)
- AffectComponent.AffectComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.BREvents — DECLARES_METHOD → AffectComponent.BREvents.getSoundObject (Runtime class dictionary)
- AffectComponent.BREvents — DECLARES_METHOD → AffectComponent.BREvents.playSound (Runtime class dictionary)
- AffectComponent.BREvents — DECLARES_METHOD → AffectComponent.BREvents.playSoundPos (Runtime class dictionary)
- AffectComponent.BREvents — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.FireCircleAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — DECLARES_METHOD → AffectComponent.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- AffectComponent.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.start (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_METHOD → AffectComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — DECLARES_PROPERTY → AffectComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- AffectComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AffectComponent.RepairAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent.TrapAffectComponent — INHERITS → AffectComponent.AffectComponent (Runtime class __bases__)
- AffectComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AffectComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- AffectComponent — IMPORTS → CGF (Runtime module namespace reference)
- AffectComponent — IMPORTS → GenericComponents (Runtime module namespace reference)
- AffectComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AffectComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:27Z | runtime_introspection | Read-only REPL inventory: 68 symbols and 66 relationships.
