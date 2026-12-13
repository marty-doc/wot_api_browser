# LSArenaSoundComponent runtime API

- Module: LSArenaSoundComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:51Z
- Symbols: 143
- Resources: 0

## Runtime symbols

### LSArenaSoundComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BATTLE_FINISH", 
    "BATTLE_START", 
    "BOTS_SPAWN", 
    "BigWorld", 
    "ComponentsHolder", 
    "DifficultyState", 
    "DynamicScriptComponent", 
    "IBattleSessionProvider", 
    "INVALID_PHASE", 
    "LSArenaPhasesComponent", 
    "LSArenaSoundComponent", 
    "LSBattleMusic", 
    "LSConvoySounds", 
    "LSEquipmentPanelSounds", 
    "LSPersonalDeathZoneSounds", 
    "LSPostMortemSounds", 
    "LSStaticDeathZoneSounds", 
    "LSTeamFightVoiceovers", 
    "LSVoiceovers", 
    "SoundGroups", 
    "WWISE", 
    "_ARENA_SOUND_COMPONENTS", 
    "_LS_MODE_WORLD", 
    "_PHASE_END_WARNING_TIME_OFFSET", 
    "_PHASE_END_WARNING_TIME_OFFSET_DELTA", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "playSound"
  ]
}

### LSArenaSoundComponent.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### LSArenaSoundComponent.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### LSArenaSoundComponent.BATTLE_FINISH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### LSArenaSoundComponent.BATTLE_START

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### LSArenaSoundComponent.ComponentsHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "addComponents", 
    "call", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### LSArenaSoundComponent.ComponentsHolder.addComponents

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

### LSArenaSoundComponent.ComponentsHolder.call

- Kind: method
- Signature: (self, method, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

### LSArenaSoundComponent.ComponentsHolder.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

### LSArenaSoundComponent.ComponentsHolder.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.ComponentsHolder"
}

### LSArenaSoundComponent.DifficultyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### LSArenaSoundComponent.DynamicScriptComponent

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

### LSArenaSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.DynamicScriptComponent"
}

### LSArenaSoundComponent.IBattleSessionProvider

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

### LSArenaSoundComponent.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.IBattleSessionProvider"
}

### LSArenaSoundComponent.INVALID_PHASE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent.LSArenaPhasesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_onAvatarReady", 
    "_onBattleLoading", 
    "_setupEnvironment", 
    "cleanBCMarkers", 
    "getInstance", 
    "hideVehicleOnMinimap", 
    "isLastPhase", 
    "onCleanBCMarkersRequested", 
    "onDestroy", 
    "onHideVehicleOnMinimap", 
    "onPhaseChanged", 
    "onPhaseTimeChanged", 
    "set_activeEnvironment", 
    "set_activePhase", 
    "set_isBCMarkersCleanupEnabled", 
    "set_timeLeft"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSArenaSoundComponent.LSArenaPhasesComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent._onBattleLoading

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent._setupEnvironment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.cleanBCMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.getInstance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.hideVehicleOnMinimap

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.isLastPhase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_activeEnvironment

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_activePhase

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaPhasesComponent.set_timeLeft

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaPhasesComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_onArenaPeriodChaned", 
    "_onAvatarReady", 
    "_onPhaseChanged", 
    "_onPhaseTimeChanged", 
    "_sessionProvider", 
    "_setPhaseStates", 
    "lsBattleGuiCtrl", 
    "onBotCreated", 
    "onDestroy"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### LSArenaSoundComponent.LSArenaSoundComponent._onArenaPeriodChaned

- Kind: method
- Signature: (self, period, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent._onPhaseChanged

- Kind: method
- Signature: (self, arenaPhases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent._onPhaseTimeChanged

- Kind: method
- Signature: (self, timeLeft, _, lastPhase, isTimerAlarmEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent._setPhaseStates

- Kind: method
- Signature: (self, activePhase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent.lsBattleGuiCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent.onBotCreated

- Kind: method
- Signature: (self, vehicleType, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSArenaSoundComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSArenaSoundComponent"
}

### LSArenaSoundComponent.LSBattleMusic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_changeMusicByEnemiesInfo", 
    "_onEnemiesInfoChanged", 
    "_playMusic", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSBattleMusic._changeMusicByEnemiesInfo

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

### LSArenaSoundComponent.LSBattleMusic._onEnemiesInfoChanged

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

### LSArenaSoundComponent.LSBattleMusic._playMusic

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

### LSArenaSoundComponent.LSBattleMusic.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

### LSArenaSoundComponent.LSBattleMusic.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

### LSArenaSoundComponent.LSBattleMusic.onPhaseChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSBattleMusic"
}

### LSArenaSoundComponent.LSConvoySounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CONVOY_PROGRESS_FINISH_VALUE", 
    "CONVOY_PROGRESS_START_VALUE", 
    "_onConvoyDistanceIndicatorChanged", 
    "_onConvoyStatusChanged", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSConvoySounds._onConvoyDistanceIndicatorChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

### LSArenaSoundComponent.LSConvoySounds._onConvoyStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

### LSArenaSoundComponent.LSConvoySounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

### LSArenaSoundComponent.LSConvoySounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSConvoySounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVE_EQUIPMENT_STAGES", 
    "_checkEquipmentState", 
    "_clearCB", 
    "_getPlayerVehicleSoulsContainer", 
    "_isAbilityReady", 
    "_isEmptySlot", 
    "_isLSEquipment", 
    "_isPlayerAlive", 
    "_onEquipmentUpdated", 
    "_onHandleEquipmentPressed", 
    "_onSoulsChanged", 
    "_onVehicleStateUpdated", 
    "_play", 
    "_playOnNextTick", 
    "_updateAbilities", 
    "onAvatarReady", 
    "onDestroy", 
    "vehicle"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._checkEquipmentState

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._clearCB

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isAbilityReady

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isEmptySlot

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isLSEquipment

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._isPlayerAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onEquipmentUpdated

- Kind: method
- Signature: (self, _, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onHandleEquipmentPressed

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onSoulsChanged

- Kind: method
- Signature: (self, newCount, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._play

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._playOnNextTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds._updateAbilities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSEquipmentPanelSounds.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSEquipmentPanelSounds"
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onPlayerEnteredDeathZone", 
    "_onPlayerLeftDeathZone", 
    "_personalDeathZonesCtrl", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds._personalDeathZonesCtrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

### LSArenaSoundComponent.LSPersonalDeathZoneSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPersonalDeathZoneSounds"
}

### LSArenaSoundComponent.LSPostMortemSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_onPostMortemSwitched", 
    "_onVehicleRespawned", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSPostMortemSounds._onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

### LSArenaSoundComponent.LSPostMortemSounds._onVehicleRespawned

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

### LSArenaSoundComponent.LSPostMortemSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

### LSArenaSoundComponent.LSPostMortemSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSPostMortemSounds"
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onVehicleReceiveDamageByDeathZone", 
    "_onVehicleStateUpdated", 
    "onAvatarReady", 
    "onDestroy", 
    "sessionProvider"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone

- Kind: method
- Signature: (self, zoneId, vehicleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, deathZoneState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

### LSArenaSoundComponent.LSStaticDeathZoneSounds.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSStaticDeathZoneSounds"
}

### LSArenaSoundComponent.LSTeamFightVoiceovers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getAlliesAliveCount", 
    "_onArenaVehicleKilled", 
    "arenaDP", 
    "onAvatarReady", 
    "onDestroy"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSTeamFightVoiceovers._getAlliesAliveCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

### LSArenaSoundComponent.LSTeamFightVoiceovers._onArenaVehicleKilled

- Kind: method
- Signature: (self, vehicleID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

### LSArenaSoundComponent.LSTeamFightVoiceovers.arenaDP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

### LSArenaSoundComponent.LSTeamFightVoiceovers.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

### LSArenaSoundComponent.LSTeamFightVoiceovers.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSTeamFightVoiceovers"
}

### LSArenaSoundComponent.LSVoiceovers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onArenaPeriodChaned", 
    "_onEnemiesInfoChanged", 
    "onAvatarReady", 
    "onDestroy", 
    "onPhaseChanged", 
    "oneMinuteLeft"
  ], 
  "bases": [
    "last_stand.gui.sounds.SoundComponentBase"
  ]
}

### LSArenaSoundComponent.LSVoiceovers._onArenaPeriodChaned

- Kind: method
- Signature: (self, period, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

### LSArenaSoundComponent.LSVoiceovers._onEnemiesInfoChanged

- Kind: method
- Signature: (self, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

### LSArenaSoundComponent.LSVoiceovers.onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

### LSArenaSoundComponent.LSVoiceovers.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

### LSArenaSoundComponent.LSVoiceovers.onPhaseChanged

- Kind: method
- Signature: (self, activePhase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

### LSArenaSoundComponent.LSVoiceovers.oneMinuteLeft

- Kind: method
- Signature: (self, lastPhase, isInDelta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSArenaSoundComponent.LSVoiceovers"
}

### LSArenaSoundComponent._LS_MODE_WORLD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent._PHASE_END_WARNING_TIME_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent._PHASE_END_WARNING_TIME_OFFSET_DELTA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### LSArenaSoundComponent.g_playerEvents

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

### LSArenaSoundComponent.playSound

- Kind: function
- Signature: (eventName)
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

- LSArenaSoundComponent.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- LSArenaSoundComponent.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.addComponents (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.call (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — DECLARES_METHOD → LSArenaSoundComponent.ComponentsHolder.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.ComponentsHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaSoundComponent.DifficultyState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_METHOD → LSArenaSoundComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSArenaSoundComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSArenaSoundComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.exit (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.getCtx (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.start (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.stop (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_METHOD → LSArenaSoundComponent.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.battleCache (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.dynamic (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.invitations (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — DECLARES_PROPERTY → LSArenaSoundComponent.IBattleSessionProvider.shared (Runtime property descriptor)
- LSArenaSoundComponent.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent._onBattleLoading (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent._setupEnvironment (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.cleanBCMarkers (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.getInstance (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.hideVehicleOnMinimap (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.isLastPhase (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_activeEnvironment (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_activePhase (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_isBCMarkersCleanupEnabled (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaPhasesComponent.set_timeLeft (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaPhasesComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onArenaPeriodChaned (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._onPhaseTimeChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent._setPhaseStates (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent.onBotCreated (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_METHOD → LSArenaSoundComponent.LSArenaSoundComponent.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSArenaSoundComponent — DECLARES_PROPERTY → LSArenaSoundComponent.LSArenaSoundComponent.lsBattleGuiCtrl (Runtime property descriptor)
- LSArenaSoundComponent.LSArenaSoundComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic._changeMusicByEnemiesInfo (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic._onEnemiesInfoChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic._playMusic (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — DECLARES_METHOD → LSArenaSoundComponent.LSBattleMusic.onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSBattleMusic — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds._onConvoyDistanceIndicatorChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds._onConvoyStatusChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — DECLARES_METHOD → LSArenaSoundComponent.LSConvoySounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSConvoySounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._checkEquipmentState (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._clearCB (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._getPlayerVehicleSoulsContainer (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isAbilityReady (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isEmptySlot (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isLSEquipment (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._isPlayerAlive (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onEquipmentUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onHandleEquipmentPressed (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onSoulsChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._onVehicleStateUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._play (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._playOnNextTick (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds._updateAbilities (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_METHOD → LSArenaSoundComponent.LSEquipmentPanelSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSEquipmentPanelSounds — DECLARES_PROPERTY → LSArenaSoundComponent.LSEquipmentPanelSounds.vehicle (Runtime property descriptor)
- LSArenaSoundComponent.LSEquipmentPanelSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerEnteredDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds._onPlayerLeftDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPersonalDeathZoneSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — DECLARES_PROPERTY → LSArenaSoundComponent.LSPersonalDeathZoneSounds._personalDeathZonesCtrl (Runtime property descriptor)
- LSArenaSoundComponent.LSPersonalDeathZoneSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds._onPostMortemSwitched (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds._onVehicleRespawned (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — DECLARES_METHOD → LSArenaSoundComponent.LSPostMortemSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSPostMortemSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleReceiveDamageByDeathZone (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds._onVehicleStateUpdated (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — DECLARES_METHOD → LSArenaSoundComponent.LSStaticDeathZoneSounds.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSStaticDeathZoneSounds — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers._getAlliesAliveCount (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers._onArenaVehicleKilled (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSTeamFightVoiceovers.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSTeamFightVoiceovers — DECLARES_PROPERTY → LSArenaSoundComponent.LSTeamFightVoiceovers.arenaDP (Runtime property descriptor)
- LSArenaSoundComponent.LSTeamFightVoiceovers — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers._onArenaPeriodChaned (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers._onEnemiesInfoChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.onAvatarReady (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.onDestroy (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.onPhaseChanged (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — DECLARES_METHOD → LSArenaSoundComponent.LSVoiceovers.oneMinuteLeft (Runtime class dictionary)
- LSArenaSoundComponent.LSVoiceovers — INHERITS → last_stand.gui.sounds.SoundComponentBase (Runtime class __bases__)
- LSArenaSoundComponent — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- LSArenaSoundComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- LSArenaSoundComponent — IMPORTS → SoundGroups (Runtime module namespace reference)
- LSArenaSoundComponent — IMPORTS → WWISE (Runtime module namespace reference)
- LSArenaSoundComponent — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:51Z | runtime_introspection | Read-only REPL inventory: 143 symbols and 139 relationships.
