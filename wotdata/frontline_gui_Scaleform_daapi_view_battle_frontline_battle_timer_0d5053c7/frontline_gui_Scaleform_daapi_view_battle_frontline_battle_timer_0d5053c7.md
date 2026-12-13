# frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:53Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "EPIC_OVERTIME_SOUND_NOTIFICATIONS", 
    "EPIC_SOUND", 
    "FrontlineBattleTimer", 
    "FrontlineBattleTimerMeta", 
    "IBattleSessionProvider", 
    "LOG_ERROR", 
    "absolute_import", 
    "avatar_getter", 
    "dependency"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.EPIC_OVERTIME_SOUND_NOTIFICATIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BF_EB_OVERTIME", 
    "BF_EB_OVERTIME_START", 
    "EB_OVERTIME_COUNTDOWN", 
    "EB_OVERTIME_COUNTDOWN_STOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.EPIC_SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_FrontlineBattleTimer__onOvertimeOver", 
    "_FrontlineBattleTimer__onOvertimeStart", 
    "_FrontlineBattleTimer__overtimeTick", 
    "_dispose", 
    "_populate", 
    "_sendTime", 
    "_setColor", 
    "_startTicking", 
    "_stopOvertimeTicking", 
    "_triggerSoundNotification", 
    "sessionProvider"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._FrontlineBattleTimer__onOvertimeOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._FrontlineBattleTimer__onOvertimeStart

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._FrontlineBattleTimer__overtimeTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._sendTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._setColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._startTicking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._stopOvertimeTicking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._triggerSoundNotification

- Kind: method
- Signature: (self, notificationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_enableOvertimeS", 
    "as_setTotalTimeWithSecondsS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta.as_enableOvertimeS

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS

- Kind: method
- Signature: (self, minutes, seconds, timeFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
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

- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.EPIC_OVERTIME_SOUND_NOTIFICATIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.EPIC_SOUND — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta.as_enableOvertimeS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta.as_setTotalTimeWithSecondsS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimerMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.battle_timers.BattleTimer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._FrontlineBattleTimer__onOvertimeOver (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._FrontlineBattleTimer__onOvertimeStart (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._FrontlineBattleTimer__overtimeTick (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._sendTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._setColor (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._startTicking (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._stopOvertimeTicking (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer._triggerSoundNotification (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.FrontlineBattleTimer — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineBattleTimerMeta.FrontlineBattleTimerMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_battle_timer — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:53Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 55 relationships.
