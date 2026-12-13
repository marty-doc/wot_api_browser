# gui.Scaleform.daapi.view.battle.shared.finish_sound_player runtime API

- Module: gui.Scaleform.daapi.view.battle.shared.finish_sound_player
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:20Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "FinishSoundPlayer", 
    "IAbstractPeriodView", 
    "IBattleFieldListener", 
    "IBattleSessionProvider", 
    "ITeamBasesListener", 
    "SoundGroups", 
    "_BATTLE_END_SOUND_TIME", 
    "_SOUND_EVENTS", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ARENA_PERIOD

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

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_checkTimeCondition", 
    "_playRoundFinished", 
    "_playSound", 
    "addCapturedTeamBase", 
    "sessionProvider", 
    "setPeriod", 
    "setTeamBaseCaptured", 
    "setTotalTime", 
    "updateDeadVehicles"
  ], 
  "bases": [
    "gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener", 
    "gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer._checkTimeCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer._playRoundFinished

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer._playSound

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.addCapturedTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.setTeamBaseCaptured

- Kind: method
- Signature: (self, clientID, playerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "updateDeadVehicles", 
    "updateTeamHealth", 
    "updateVehicleHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener.updateDeadVehicles

- Kind: method
- Signature: (self, aliveAllies, deadAllies, aliveEnemies, deadEnemies)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener.updateTeamHealth

- Kind: method
- Signature: (self, alliesHP, enemiesHP, totalAlliesHP, totalEnemiesHP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener.updateVehicleHealth

- Kind: method
- Signature: (self, vehicleID, newHealth, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider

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

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "addCapturedTeamBase", 
    "addCapturingTeamBase", 
    "blockTeamBaseCapturing", 
    "removeTeamBase", 
    "removeTeamsBases", 
    "setNoBaseCapturing", 
    "setOffsetForEnemyPoints", 
    "setTeamBaseCaptured", 
    "stopTeamBaseCapturing", 
    "updateTeamBasePoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.addCapturedTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, rate, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.blockTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.removeTeamBase

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.setNoBaseCapturing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.setOffsetForEnemyPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.setTeamBaseCaptured

- Kind: method
- Signature: (self, clientID, playerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.stopTeamBaseCapturing

- Kind: method
- Signature: (self, clientID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.updateTeamBasePoints

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player._BATTLE_END_SOUND_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.shared.finish_sound_player._SOUND_EVENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASE_CAPTURED", 
    "LAST_KILL", 
    "TIME_IS_OVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer._checkTimeCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer._playRoundFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer._playSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.addCapturedTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.setTeamBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — INHERITS → gui.battle_control.controllers.battle_field_ctrl.IBattleFieldListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.FinishSoundPlayer — INHERITS → gui.battle_control.controllers.team_bases_ctrl.ITeamBasesListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener.updateDeadVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener.updateTeamHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener.updateVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleFieldListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.addCapturedTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.addCapturingTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.blockTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.removeTeamBase (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.removeTeamsBases (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.setNoBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.setOffsetForEnemyPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.setTeamBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.stopTeamBaseCapturing (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener.updateTeamBasePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player.ITeamBasesListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player._SOUND_EVENTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.finish_sound_player — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:20Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 74 relationships.
