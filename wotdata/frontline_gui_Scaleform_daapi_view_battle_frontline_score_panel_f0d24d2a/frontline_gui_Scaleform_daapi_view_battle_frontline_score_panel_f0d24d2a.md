# frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel runtime API

- Module: frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:56Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "EPIC_CONSTS", 
    "FrontlineScorePanel", 
    "FrontlineScorePanelMeta", 
    "IBattleSessionProvider", 
    "LOG_ERROR", 
    "PlayerMission", 
    "absolute_import", 
    "dependency", 
    "division", 
    "viewitems"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.ARENA_PERIOD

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.EPIC_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "BASE_NEGATIVE_STATE", 
    "BASE_NEUTRAL_STATE", 
    "BASE_POSITIVE_STATE", 
    "BATTLE_LOST", 
    "BATTLE_WON", 
    "BAYONET_MESSAGE_ATK", 
    "BAYONET_MESSAGE_DEF", 
    "BOMBING_WARNING", 
    "DEFENDERS_REINFORCED_ATK", 
    "DEFENDERS_REINFORCED_DEF", 
    "HQ_BATTLE_START_ATK", 
    "HQ_BATTLE_START_DEF", 
    "HQ_DESTROYED_ATK", 
    "HQ_DESTROYED_DEF", 
    "LANE_1", 
    "LANE_2", 
    "LANE_3", 
    "MSG_HQ_ATTACK_ATK", 
    "MSG_HQ_ATTACK_DEF", 
    "MSG_OBJECTIVE_BASE_ATK", 
    "MSG_OBJECTIVE_BASE_DEF", 
    "MSG_OBJECTIVE_HQ_ATK", 
    "MSG_OBJECTIVE_HQ_DEF", 
    "MSG_OVERTIME", 
    "MSG_ZONE_CONTESTED_ATK", 
    "MSG_ZONE_CONTESTED_DEF", 
    "OTHERZONE_TRANSITION_ATK", 
    "OTHERZONE_TRANSITION_DEF", 
    "PLAYER_LANE_LIMIT_REACHED", 
    "PRIMARY_BASE_MISSION", 
    "PRIMARY_EMPTY_MISSION", 
    "PRIMARY_HQ_MISSION", 
    "PRIMARY_REGROUP_MISSION", 
    "PRIMARY_WAYPOINT_MISSION", 
    "PROTECTION_ZONE_WARNING", 
    "RANK_MESSAGE", 
    "RECOVERY_ACTIVE", 
    "RECOVERY_AVAILABLE", 
    "RECOVERY_BLOCKED", 
    "RECOVERY_CANCELED", 
    "RECOVERY_UNAVAILABLE", 
    "RESUPPLY_BLOCKED", 
    "RESUPPLY_FULL", 
    "RESUPPLY_READY", 
    "SECTOR_BOMBING", 
    "SECTOR_CAPTURED", 
    "SECTOR_CLOSED", 
    "SECTOR_CLOSING", 
    "SECTOR_FIGHTING", 
    "SELECTED_UI_MODE", 
    "SPECIFIC_TIME", 
    "SPECIFIC_TIME_POSITIVE", 
    "SPECTATOR_MODE_DEATHCAM", 
    "SPECTATOR_MODE_FOLLOW", 
    "SPECTATOR_MODE_FREECAM", 
    "SPECTATOR_VIEW_STATES", 
    "SPG_LIMIT_REACHED", 
    "TARGET_BASE", 
    "TARGET_HQ", 
    "TARGET_NONE", 
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER", 
    "TOP_RANK", 
    "UI_MODE_ATTACKER", 
    "UI_MODE_DEFENDER", 
    "ZONE_DEATH_TIMER_DELAY", 
    "ZONE_TRANSITION_ATK", 
    "ZONE_TRANSITION_DEF", 
    "ZONE_TRANSITION_MESSAGE_ATK", 
    "ZONE_TRANSITION_MESSAGE_DEF"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_FrontlineScorePanel__onArenaPeriodChange", 
    "_FrontlineScorePanel__onDestructibleEntityAdded", 
    "_FrontlineScorePanel__onDestructibleEntityHealthChanged", 
    "_FrontlineScorePanel__onHQBattleStarted", 
    "_FrontlineScorePanel__onHQDestroyed", 
    "_FrontlineScorePanel__onNearestObjectiveChanged", 
    "_FrontlineScorePanel__onPlayerMissionReset", 
    "_FrontlineScorePanel__onPlayerMissionUpdated", 
    "_FrontlineScorePanel__onRespawnVisibilityChanged", 
    "_FrontlineScorePanel__onSectorBaseAdded", 
    "_FrontlineScorePanel__onSectorBaseCaptured", 
    "_FrontlineScorePanel__onSectorBasePointsUpdate", 
    "_FrontlineScorePanel__onSpectatorModeChanged", 
    "_FrontlineScorePanel__onVehicleDeployed", 
    "_FrontlineScorePanel__removeTarget", 
    "_FrontlineScorePanel__updateTarget", 
    "_dispose", 
    "_populate", 
    "sessionProvider"
  ], 
  "bases": [
    "frontline.gui.Scaleform.daapi.view.meta.FrontlineScorePanelMeta.FrontlineScorePanelMeta"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onArenaPeriodChange

- Kind: method
- Signature: (self, arenaPeriod, endTime, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityAdded

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, hqID, newHealth, maxHealth, attackerID, attackReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQBattleStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQDestroyed

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onNearestObjectiveChanged

- Kind: method
- Signature: (self, objID, objDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionUpdated

- Kind: method
- Signature: (self, mission, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onRespawnVisibilityChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseAdded

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseCaptured

- Kind: method
- Signature: (self, id_, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBasePointsUpdate

- Kind: method
- Signature: (self, id_, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSpectatorModeChanged

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onVehicleDeployed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__removeTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__updateTarget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_headquarterDestroyedS", 
    "as_setPrebattleTimerS", 
    "as_setTargetS", 
    "as_updateBasesS", 
    "as_updateHeadquarterHealthS", 
    "as_updatePointsForBaseS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_headquarterDestroyedS

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setPrebattleTimerS

- Kind: method
- Signature: (self, remainingPrebattleTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setTargetS

- Kind: method
- Signature: (self, targetType, targetId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateBasesS

- Kind: method
- Signature: (self, west, center, east)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateHeadquarterHealthS

- Kind: method
- Signature: (self, id, healthInPercent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updatePointsForBaseS

- Kind: method
- Signature: (self, idx, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider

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

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PlayerMissionData", 
    "generateData", 
    "isBaseMission", 
    "isEmptyMission", 
    "isObjectivesMission"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.generateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isBaseMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isEmptyMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isObjectivesMission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission"
}

### frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.viewitems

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

- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.EPIC_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_headquarterDestroyedS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setPrebattleTimerS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_setTargetS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateBasesS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updateHeadquarterHealthS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta.as_updatePointsForBaseS (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanelMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onArenaPeriodChange (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onDestructibleEntityHealthChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQBattleStarted (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onHQDestroyed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onNearestObjectiveChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionReset (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onPlayerMissionUpdated (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onRespawnVisibilityChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseAdded (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBaseCaptured (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSectorBasePointsUpdate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onSpectatorModeChanged (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__onVehicleDeployed (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__removeTarget (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._FrontlineScorePanel__updateTarget (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._dispose (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel._populate (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.FrontlineScorePanel — INHERITS → frontline.gui.Scaleform.daapi.view.meta.FrontlineScorePanelMeta.FrontlineScorePanelMeta (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.start (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — DECLARES_PROPERTY → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.generateData (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isBaseMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isEmptyMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission — DECLARES_METHOD → frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission.isObjectivesMission (Runtime class dictionary)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel.PlayerMission — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel — IMPORTS → BigWorld (Runtime module namespace reference)
- frontline.gui.Scaleform.daapi.view.battle.frontline_score_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:56Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 70 relationships.
