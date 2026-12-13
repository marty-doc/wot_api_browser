# gui.battle_control.controllers.aiming_sounds_ctrl runtime API

- Module: gui.battle_control.controllers.aiming_sounds_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:10Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.aiming_sounds_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AimingSoundsCtrl", 
    "BATTLE_CTRL_ID", 
    "IAimingSoundsCtrl", 
    "IBattleSessionProvider", 
    "_AIMING_SOUND", 
    "_DUAL_ACC_SOUND", 
    "_EMPTY_SOUND", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "division", 
    "typing"
  ]
}

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AimingSoundsCtrl__playSoundNotification", 
    "_AimingSoundsCtrl__sessionProvider", 
    "_AimingSoundsCtrl__setAimingEnded", 
    "_AimingSoundsCtrl__setDualAimingEnded", 
    "_AimingSoundsCtrl__updateDispersion", 
    "getControllerID", 
    "updateDispersion"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl"
  ]
}

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__playSoundNotification

- Kind: method
- Signature: (self, notification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setAimingEnded

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setDualAimingEnded

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__updateDispersion

- Kind: method
- Signature: (self, multFactor, aimingFactor, idealFactor, aimingSetter, notification, skipNotification)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.updateDispersion

- Kind: method
- Signature: (self, shotFactor, multFactor, aimingFactor, idealFactor, dualAccMultFactor, dualAccFactor, idealDualAccFactor, hasDualAcc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "startControl", 
    "stopControl", 
    "updateDispersion"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.startControl

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.updateDispersion

- Kind: method
- Signature: (self, shotFactor, multFactor, aimingFactor, idealFactor, dualAccMultFactor, dualAccFactor, idealDualAccFactor, hasDualAcc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.aiming_sounds_ctrl._AIMING_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.aiming_sounds_ctrl._DUAL_ACC_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.controllers.aiming_sounds_ctrl._EMPTY_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__playSoundNotification (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setAimingEnded (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__setDualAimingEnded (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl._AimingSoundsCtrl__updateDispersion (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl.updateDispersion (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.AimingSoundsCtrl — INHERITS → gui.battle_control.arena_info.interfaces.IAimingSoundsCtrl (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl.BATTLE_CTRL_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.startControl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl.updateDispersion (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IAimingSoundsCtrl — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.aiming_sounds_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.aiming_sounds_ctrl — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.aiming_sounds_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.aiming_sounds_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:01Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 51 relationships.
