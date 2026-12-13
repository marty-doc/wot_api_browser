# gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter runtime API

- Module: gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:33Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IBattleSessionProvider", 
    "PrebattleHighlightsPlayerStatsModel", 
    "StatisticsSubPresenter", 
    "StatsParameterModel", 
    "SubModelPresenter", 
    "_STATS_PARAMS_TO_MODEL_MAP", 
    "absolute_import", 
    "dependency", 
    "getStatsParametersToModelMap", 
    "typing"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider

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

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getStatsParams", 
    "getStatsParamsType", 
    "getVehId", 
    "setStatsParams", 
    "setVehId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParamsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getVehId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setStatsParams

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setVehId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_StatisticsSubPresenter__sessionProvider", 
    "packModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter.packModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ACCOUNT_BATTLES_COUNT", 
    "ACCOUNT_FUN_AGE", 
    "ACCOUNT_FUN_TREES_DESTROYED", 
    "ACCOUNT_SESSION_BATTLES_COUNT", 
    "ACCOUNT_SESSION_TOTAL_ASSISTED", 
    "ACCOUNT_SESSION_TOTAL_DAMAGE_BLOCKED_BY_ARMOR", 
    "ACCOUNT_SESSION_TOTAL_DAMAGE_DEALT", 
    "ACCOUNT_SESSION_TOTAL_FRAGS", 
    "ACCOUNT_SESSION_TOTAL_SPOTTED", 
    "ACCOUNT_SESSION_TOTAL_TANKS_USED", 
    "ACCOUNT_SESSION_TOTAL_WINS", 
    "ACCOUNT_SESSION_WIN_STREAK", 
    "ACCOUNT_TOTAL_DAMAGE_DEALT", 
    "ACCOUNT_TOTAL_MILEAGE", 
    "ACCOUNT_TOTAL_SPOTTED", 
    "ACCOUNT_TOTAL_WINS", 
    "CURRENT_TANK_ASSISTED", 
    "CURRENT_TANK_BATTLES_COUNT", 
    "CURRENT_TANK_DAMAGE_BLOCKED_BY_ARMOR", 
    "CURRENT_TANK_DAMAGE_DEALT", 
    "CURRENT_TANK_FRAGS", 
    "CURRENT_TANK_SESSION_BATTLES_COUNT", 
    "CURRENT_TANK_SESSION_MAX_ASSISTED", 
    "CURRENT_TANK_SESSION_MAX_DAMAGE_BLOCKED_BY_ARMOR", 
    "CURRENT_TANK_SESSION_MAX_DAMAGE_DEALT", 
    "CURRENT_TANK_SESSION_MAX_FRAGS", 
    "CURRENT_TANK_SESSION_MAX_SPOTTED", 
    "CURRENT_TANK_SESSION_MAX_SURVIVED", 
    "CURRENT_TANK_SESSION_WIN_STREAK", 
    "CURRENT_TANK_SPOTTED", 
    "CURRENT_TANK_WINS", 
    "_initialize", 
    "getParameter", 
    "getValue", 
    "setParameter", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getParameter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setParameter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter"
}

### gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.getStatsParametersToModelMap

- Kind: function
- Signature: ()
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

- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.start (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParams (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getStatsParamsType (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.getVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setStatsParams (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel.setVehId (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.PrebattleHighlightsPlayerStatsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter.packModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatisticsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel._initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getParameter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.getValue (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setParameter (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel.setValue (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.StatsParameterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_METHOD → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — DECLARES_PROPERTY → gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.battle.prebattle_highlights.presenters.statistics_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:33Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 67 relationships.
