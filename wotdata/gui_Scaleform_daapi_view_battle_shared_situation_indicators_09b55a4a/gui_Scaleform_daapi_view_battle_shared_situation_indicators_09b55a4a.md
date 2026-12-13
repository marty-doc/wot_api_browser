# gui.Scaleform.daapi.view.battle.shared.situation_indicators runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.situation_indicators
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:29Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.situation_indicators

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "IBattleSessionProvider", 
    "PerkState", 
    "PerksSounds", 
    "R", 
    "SituationIndicators", 
    "SituationIndicatorsMeta", 
    "VEHICLE_VIEW_STATE", 
    "VEHICLE_VIEW_STATE_ID_TO_WEATHER_ZONE_NAME", 
    "WWISE", 
    "WeatherState", 
    "_getTooltip", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_replayEvents", 
    "makeTooltip", 
    "tankmen", 
    "viewitems"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerkState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerksSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "PERK", 
    "PERK_STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_SituationIndicators__onVehicleControlling", 
    "_SituationIndicators__onVehicleStateUpdated", 
    "_destroy", 
    "_dispose", 
    "_getLifeTime", 
    "_onReplayPaused", 
    "_populate", 
    "clearHUD", 
    "sessionProvider", 
    "setPerks", 
    "updatePerks"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SituationIndicatorsMeta.SituationIndicatorsMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleControlling

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._getLifeTime

- Kind: method
- Signature: (self, perkData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._onReplayPaused

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.clearHUD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.setPerks

- Kind: method
- Signature: (self, perks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.updatePerks

- Kind: method
- Signature: (self, changedPerks, prevPerks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_clearPanelS", 
    "as_replayPauseS", 
    "as_setPerksS", 
    "as_setWeatherS", 
    "as_updatePerkS", 
    "as_updateWeatherS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_clearPanelS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_replayPauseS

- Kind: method
- Signature: (self, isPaused)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setPerksS

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setWeatherS

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updatePerkS

- Kind: method
- Signature: (self, perkName, state, duration, lifeTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updateWeatherS

- Kind: method
- Signature: (self, weatherName, state, toolTip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.WeatherState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators._getTooltip

- Kind: function
- Signature: (weatherName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.g_replayEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_ReplayEvents__isLastWarpRewind", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onPlaybackSpeedChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isRecording", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpFinish", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPause", 
      "type": "Event.Event"
    }, 
    {
      "name": "onWatcherNotify", 
      "type": "Event.Event"
    }, 
    {
      "name": "onMuteSound", 
      "type": "Event.Event"
    }, 
    {
      "name": "onReplayTerminated", 
      "type": "Event.Event"
    }, 
    {
      "name": "_ReplayEvents__isTimeWarp", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_ReplayEvents__isPlaying", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onTimeWarpStart", 
      "type": "Event.Event"
    }
  ], 
  "class": "ReplayEvents._ReplayEvents"
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.situation_indicators.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerkState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.PerksSounds — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_clearPanelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_replayPauseS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setPerksS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_setWeatherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updatePerkS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta.as_updateWeatherS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicatorsMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleControlling (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._SituationIndicators__onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._getLifeTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._onReplayPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.clearHUD (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.setPerks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators.updatePerks (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.SituationIndicators — INHERITS → gui.Scaleform.daapi.view.meta.SituationIndicatorsMeta.SituationIndicatorsMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators.WeatherState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators — EXPOSES_RUNTIME_INSTANCE → ReplayEvents._ReplayEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators — IMPORTS → WWISE (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.situation_indicators — IMPORTS → items.tankmen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:29Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 71 relationships.
