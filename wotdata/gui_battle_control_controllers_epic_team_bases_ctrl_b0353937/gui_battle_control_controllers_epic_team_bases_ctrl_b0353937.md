# gui.battle_control.controllers.epic_team_bases_ctrl runtime API

- Module: gui.battle_control.controllers.epic_team_bases_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:06Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.epic_team_bases_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BattleReplay", 
    "BattleTeamsBasesController", 
    "BigWorld", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicBattleTeamsBasesController", 
    "EpicBattleTeamsBasesPlayer", 
    "IBattleSessionProvider", 
    "LOG_ERROR", 
    "absolute_import", 
    "createEpicTeamsBasesCtrl", 
    "dependency", 
    "makeClientTeamBaseID"
  ]
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_BattleTeamsBasesController__addUpdateCallback", 
    "_BattleTeamsBasesController__arenaVisitor", 
    "_BattleTeamsBasesController__battleCtx", 
    "_BattleTeamsBasesController__callbackIDs", 
    "_BattleTeamsBasesController__captured", 
    "_BattleTeamsBasesController__clearUpdateCallback", 
    "_BattleTeamsBasesController__clearUpdateCallbacks", 
    "_BattleTeamsBasesController__clientIDs", 
    "_BattleTeamsBasesController__hasBaseID", 
    "_BattleTeamsBasesController__onRoundFinished", 
    "_BattleTeamsBasesController__onTeamChanged", 
    "_BattleTeamsBasesController__playCaptureSound", 
    "_BattleTeamsBasesController__points", 
    "_BattleTeamsBasesController__snap", 
    "_BattleTeamsBasesController__sounds", 
    "_BattleTeamsBasesController__stopCaptureSound", 
    "_BattleTeamsBasesController__stopCaptureSounds", 
    "_BattleTeamsBasesController__tickToUpdatePoints", 
    "_addCapturingTeamBase", 
    "_containsClientID", 
    "_getPoints", 
    "_getProgressRate", 
    "_getSnapDictForClientID", 
    "_removeBarEntry", 
    "_setSnapForClientID", 
    "_teamBaseLeft", 
    "_updatePoints", 
    "clearViewComponents", 
    "getControllerID", 
    "getTeamBasePoints", 
    "invalidateTeamBaseCaptured", 
    "invalidateTeamBasePoints", 
    "isTeamBaseCaptured", 
    "removeTeamsBases", 
    "sessionProvider", 
    "setViewComponents", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.ITeamsBasesController", 
    "gui.battle_control.view_components.ViewComponentsController"
  ]
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound

- Kind: method
- Signature: (self, playerTeam, baseTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._containsClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getPoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getProgressRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._removeBarEntry

- Kind: method
- Signature: (self, clientID, baseTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID

- Kind: method
- Signature: (self, clientID, points, rate, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft

- Kind: method
- Signature: (self, points, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._updatePoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.clearViewComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured

- Kind: method
- Signature: (self, baseTeam, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints

- Kind: method
- Signature: (self, baseTeam, baseID, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.setViewComponents

- Kind: method
- Signature: (self, *components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_EpicBattleTeamsBasesController__invalidateTeamBaseCaptured", 
    "_EpicBattleTeamsBasesController__invalidateTeamBasePoints", 
    "_EpicBattleTeamsBasesController__isInMyLane", 
    "_EpicBattleTeamsBasesController__onPlayerPhysicalLaneUpdated", 
    "_EpicBattleTeamsBasesController__onSectorBaseCaptured", 
    "_EpicBattleTeamsBasesController__onSectorBasePointsUpdate", 
    "_addCapturingTeamBase", 
    "_teamBaseLeft", 
    "_updatePoints", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController"
  ]
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBaseCaptured

- Kind: method
- Signature: (self, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBasePoints

- Kind: method
- Signature: (self, baseID, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__isInMyLane

- Kind: method
- Signature: (self, baseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onPlayerPhysicalLaneUpdated

- Kind: method
- Signature: (self, laneID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBasePointsUpdate

- Kind: method
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._addCapturingTeamBase

- Kind: method
- Signature: (self, clientID, playerTeam, points, timeLeft, invadersCnt, capturingStopped)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._teamBaseLeft

- Kind: method
- Signature: (self, points, invadersCnt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._updatePoints

- Kind: method
- Signature: (self, clientID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.startControl

- Kind: method
- Signature: (self, battleCtx, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getProgressRate"
  ], 
  "bases": [
    "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController"
  ]
}

### gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer._getProgressRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider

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

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider"
}

### gui.battle_control.controllers.epic_team_bases_ctrl.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.epic_team_bases_ctrl.createEpicTeamsBasesCtrl

- Kind: function
- Signature: (setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.epic_team_bases_ctrl.makeClientTeamBaseID

- Kind: function
- Signature: (team, baseID)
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

- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__addUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallback (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__clearUpdateCallbacks (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__hasBaseID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onRoundFinished (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__onTeamChanged (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__playCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSound (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__stopCaptureSounds (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._BattleTeamsBasesController__tickToUpdatePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._containsClientID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getPoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._getSnapDictForClientID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._removeBarEntry (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._setSnapForClientID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._teamBaseLeft (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController._updatePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.clearViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.getTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.isTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.removeTeamsBases (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.setViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — INHERITS → gui.battle_control.arena_info.interfaces.ITeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.BattleTeamsBasesController — INHERITS → gui.battle_control.view_components.ViewComponentsController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__invalidateTeamBasePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__isInMyLane (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onPlayerPhysicalLaneUpdated (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBaseCaptured (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._EpicBattleTeamsBasesController__onSectorBasePointsUpdate (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._addCapturingTeamBase (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._teamBaseLeft (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController._updatePoints (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController — INHERITS → gui.battle_control.controllers.team_bases_ctrl.BattleTeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer._getProgressRate (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesPlayer — INHERITS → gui.battle_control.controllers.epic_team_bases_ctrl.EpicBattleTeamsBasesController (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_METHOD → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.epic_team_bases_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.epic_team_bases_ctrl — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.epic_team_bases_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.epic_team_bases_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:06Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 85 relationships.
