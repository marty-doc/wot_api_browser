# frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:54Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "DroneMusicPlayer", 
    "FrontlineDroneMusicPlayer", 
    "IBattleSessionProvider", 
    "LOG_DEBUG", 
    "WWISE", 
    "_BaseCaptureCondition", 
    "_Condition", 
    "_FRONTLINE_MUSIC_STATE_GROUP", 
    "_FrontlineAlliedBaseCaptureCondition", 
    "_FrontlineBaseCaptureCondition", 
    "_FrontlineCondition", 
    "_FrontlineEnemyBaseCaptureCondition", 
    "_FrontlineMainObjectivesNumDestroyedCondition", 
    "_FrontlineMainObjectivesTotalHealthCondition", 
    "_FrontlineRespawnViewCondition", 
    "_FrontlineTimeRemainedCondition", 
    "_FrontlineZoneTransitionCondition", 
    "_MusicID", 
    "_RtpcEvents", 
    "_SEVERITY_TO_MUSIC_ID", 
    "_Severity", 
    "_TimeRemainedCondition", 
    "_delegate", 
    "_initCondition", 
    "absolute_import", 
    "dependency", 
    "partial", 
    "time", 
    "viewvalues"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.ARENA_PERIOD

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_DroneMusicPlayer__checkFullInitialization", 
    "_DroneMusicPlayer__checkInitialization", 
    "_DroneMusicPlayer__isMusicCurrentlyPlaying", 
    "_DroneMusicPlayer__isProperBattlePeroid", 
    "_DroneMusicPlayer__onConditionChangedItself", 
    "_DroneMusicPlayer__playMusic", 
    "_DroneMusicPlayer__specialSounds", 
    "_DroneMusicPlayer__stopMusic", 
    "_SETTING_TO_CONDITION_MAPPING", 
    "_delegateToConditions", 
    "_initializeConditionsData", 
    "_initializeMusicData", 
    "_launchEvent", 
    "_playMusic", 
    "_playingMusicID", 
    "_setPlayingMusicID", 
    "_stopMusic", 
    "_validateConditions", 
    "addCapturingTeamBase", 
    "arenaLoadCompleted", 
    "detachedFromCtrl", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setNoBaseCapturing", 
    "setPeriod", 
    "setTotalTime", 
    "updateDeadVehicles", 
    "updateTeamBasePoints", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
    "gui.battle_control.view_components.IViewComponentsCtrlListener", 
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._delegateToConditions

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeConditionsData

- Kind: method
- Signature: (self, arena_type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeMusicData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._launchEvent

- Kind: method
- Signature: (self, soundType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playingMusicID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._setPlayingMusicID

- Kind: method
- Signature: (self, playingMusicID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._stopMusic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._validateConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.addCapturingTeamBase

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamBase

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamsBases

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setNoBaseCapturing

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setPeriod

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setTotalTime

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateDeadVehicles

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamBasePoints

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamHealth

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FrontlineDroneMusicPlayer__setEpicMusicState", 
    "_SETTING_TO_CONDITION_MAPPING", 
    "_validateConditions", 
    "detachedFromCtrl", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated", 
    "setTeamBaseCaptured"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._FrontlineDroneMusicPlayer__setEpicMusicState

- Kind: method
- Signature: (self, stateGroup, currentSeverity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._validateConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.detachedFromCtrl

- Kind: method
- Signature: (self, ctrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onRespawnVisibilityChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.setTeamBaseCaptured

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BaseCaptureCondition__setRtpcGlobal", 
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask", 
    "_onCooldownOver", 
    "_pointsToBase", 
    "_validatePoints", 
    "addCapturingTeamBase", 
    "dispose", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal

- Kind: method
- Signature: (self, points, invadersCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcPointsID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getValidBaseMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._onCooldownOver

- Kind: method
- Signature: (self, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._pointsToBase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._validatePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.addCapturingTeamBase

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.setNoBaseCapturing

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.updateTeamBasePoints

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_updateValidValue", 
    "addCapturingTeamBase", 
    "dispose", 
    "getSeverity", 
    "isInitialized", 
    "isSatisfied", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setTotalTime", 
    "updateDeadVehicles", 
    "updateTeamBasePoints", 
    "updateTeamHealth"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition._updateValidValue

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.getSeverity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isInitialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isSatisfied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamBasePoints

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FRONTLINE_MUSIC_STATE_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcInvadersCountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcPointsID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getValidBaseMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onRespawnVisibilityChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, waypointSectorTimeTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_validatePoints", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated", 
    "setTeamBaseCaptured"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition._validatePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onRespawnVisibilityChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, waypointSectorTimeTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.setTeamBaseCaptured

- Kind: method
- Signature: (self, clientID, playerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onRespawnVisibilityChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, waypointSectorTimeTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getRtpcInvadersCountID", 
    "_getRtpcPointsID", 
    "_getValidBaseMask", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcInvadersCountID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcPointsID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getValidBaseMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onRespawnVisibilityChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, waypointSectorTimeTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onDestructibleEntityHealthChanged"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onDestructibleEntityHealthChanged"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onRespawnVisibilityChanged"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition.onRespawnVisibilityChanged

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FrontlineTimeRemainedCondition__onEpicTimeRemainedCooldownOver", 
    "_isCriticalAchieved", 
    "dispose", 
    "onDestructibleEntityHealthChanged", 
    "onRespawnVisibilityChanged", 
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._FrontlineTimeRemainedCondition__onEpicTimeRemainedCooldownOver

- Kind: method
- Signature: (self, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._isCriticalAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onRespawnVisibilityChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, waypointSectorTimeTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onWaypointsForPlayerActivated"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition.onWaypointsForPlayerActivated

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._MusicID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "INTENSIVE", 
    "RELAXED", 
    "STOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._RtpcEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALLIES_BASE_POINTS_CAPTURING", 
    "ALLIES_INVADERS_COUNT", 
    "ENEMIES_BASE_POINTS_CAPTURING", 
    "ENEMIES_INVADERS_COUNT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Severity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NONE", 
    "VERY_HIGH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_isCriticalAchieved", 
    "_period", 
    "_totalTime", 
    "setPeriod", 
    "setTotalTime"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._isCriticalAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._period

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._totalTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._delegate

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._initCondition

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.viewvalues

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

- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkFullInitialization (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__checkInitialization (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isMusicCurrentlyPlaying (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__isProperBattlePeroid (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__onConditionChangedItself (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__playMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._DroneMusicPlayer__stopMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._delegateToConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeConditionsData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._initializeMusicData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._launchEvent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._setPlayingMusicID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._stopMusic (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._validateConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.addCapturingTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.arenaLoadCompleted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.detachedFromCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.removeTeamsBases (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setNoBaseCapturing (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setPeriod (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.setTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateDeadVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamBasePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer.updateTeamHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer._playingMusicID (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.DroneMusicPlayer — INHERITS → gui.battle_control.view_components.IViewComponentsCtrlListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._FrontlineDroneMusicPlayer__setEpicMusicState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer._validateConditions (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.detachedFromCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer.setTeamBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.FrontlineDroneMusicPlayer — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player.DroneMusicPlayer (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._BaseCaptureCondition__setRtpcGlobal (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._onCooldownOver (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._validatePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.addCapturingTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.removeTeamsBases (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.setNoBaseCapturing (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition.updateTeamBasePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition._pointsToBase (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._BaseCaptureCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition._updateValidValue (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.addCapturingTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.getSeverity (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isInitialized (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.isSatisfied (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.removeTeamsBases (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.setTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateDeadVehicles (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamBasePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition.updateTeamHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Condition — INHERITS → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineAlliedBaseCaptureCondition — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition._validatePoints (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition.setTeamBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._BaseCaptureCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcInvadersCountID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getRtpcPointsID (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition._getValidBaseMask (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineEnemyBaseCaptureCondition — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineBaseCaptureCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesNumDestroyedCondition — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineMainObjectivesTotalHealthCondition — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineRespawnViewCondition — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._FrontlineTimeRemainedCondition__onEpicTimeRemainedCooldownOver (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition._isCriticalAchieved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineTimeRemainedCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._TimeRemainedCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition.onWaypointsForPlayerActivated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineZoneTransitionCondition — INHERITS → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._FrontlineCondition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._MusicID — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._RtpcEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._Severity — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._isCriticalAchieved (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setPeriod (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition.setTotalTime (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._period (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition._totalTime (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player._TimeRemainedCondition — INHERITS → gui.Scaleform.daapi.view.battle.shared.drone_music_player._Condition (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player — IMPORTS → WWISE (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_drone_music_player — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:54Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 158 relationships.
