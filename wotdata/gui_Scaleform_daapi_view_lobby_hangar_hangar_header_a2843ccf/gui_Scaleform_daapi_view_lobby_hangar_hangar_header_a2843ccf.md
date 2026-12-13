# gui.Scaleform.daapi.view.lobby.hangar.hangar_header runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.hangar_header
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:12Z
- Symbols: 366
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ActiveWidgets", 
    "BigWorld", 
    "HANGAR_ALIASES", 
    "HangarHeader", 
    "HangarHeaderMeta", 
    "IBattleMattersController", 
    "IBattleRoyaleController", 
    "IEventBoardController", 
    "IEventBoardsListener", 
    "IEventsCache", 
    "IGlobalListener", 
    "IHangarGuiController", 
    "ILimitedUIController", 
    "ILiveOpsWebEventsController", 
    "ILobbyContext", 
    "IMapboxController", 
    "IMarathonEventsController", 
    "IRankedBattlesController", 
    "LUI_RULES", 
    "QuestFlagTypes", 
    "_SCREEN_WIDTH_FOR_MARATHON_GROUP", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_guiResetters", 
    "getSupportedArenaBonusTypeFor", 
    "logging", 
    "typing"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CENTER", 
    "LEFT", 
    "RIGHT", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets.update

- Kind: method
- Signature: (self, position, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_HangarHeader__battleMattersController", 
    "_HangarHeader__battleRoyaleController", 
    "_HangarHeader__getCurentArenaBonusType", 
    "_HangarHeader__hangarGuiCtrl", 
    "_HangarHeader__limitedUIController", 
    "_HangarHeader__liveOpsWebEventsController", 
    "_HangarHeader__lobbyContext", 
    "_HangarHeader__mapboxCtrl", 
    "_HangarHeader__onBattleMattersStateChanged", 
    "_HangarHeader__onChangeScreenResolution", 
    "_HangarHeader__onServerSettingChanged", 
    "_HangarHeader__rankedController", 
    "_HangarHeader__screenWidth", 
    "_HangarHeader__updateBattleMattersEntryPoint", 
    "_HangarHeader__updateRightWidget", 
    "_HangarHeader__updateVOHeader", 
    "_HangarHeader__updateWidget", 
    "_currentVehicle", 
    "_dispose", 
    "_eventsCache", 
    "_eventsController", 
    "_makeHeaderVO", 
    "_marathonsCtrl", 
    "_populate", 
    "onPrbEntitySwitched", 
    "onQuestBtnClick", 
    "onUpdateHangarFlag", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.HangarHeaderMeta.HangarHeaderMeta", 
    "gui.prb_control.entities.listener.IGlobalListener", 
    "gui.event_boards.listener.IEventBoardsListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__getCurentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onBattleMattersStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onChangeScreenResolution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateBattleMattersEntryPoint

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateRightWidget

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateVOHeader

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateWidget

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._makeHeaderVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onQuestBtnClick

- Kind: method
- Signature: (self, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onUpdateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_addEntryPointS", 
    "as_addSecondaryEntryPointS", 
    "as_setDataS", 
    "onQuestBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addEntryPointS

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addSecondaryEntryPointS

- Kind: method
- Signature: (self, alias, isRight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.onQuestBtnClick

- Kind: method
- Signature: (self, questType, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onUpdateHangarFlag"
  ], 
  "bases": [
    "gui.shared.utils.listeners_collection.ListenersCollection"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener.onUpdateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.addMarathon

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.QuestFlagTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ROYALE", 
    "ELEN", 
    "EPIC", 
    "MAPBOX", 
    "MARATHON", 
    "PERSONAL_MISSIONS", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header._SCREEN_WIDTH_FOR_MARATHON_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.hangar_header.getSupportedArenaBonusTypeFor

- Kind: function
- Signature: (queueType, isInUnit)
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

- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ActiveWidgets — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addEntryPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_addSecondaryEntryPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta.onQuestBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeaderMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__getCurentArenaBonusType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onBattleMattersStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onChangeScreenResolution (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateBattleMattersEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateRightWidget (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateVOHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._HangarHeader__updateWidget (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._makeHeaderVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onQuestBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.onUpdateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — INHERITS → gui.Scaleform.daapi.view.meta.HangarHeaderMeta.HangarHeaderMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — INHERITS → gui.event_boards.listener.IEventBoardsListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.HangarHeader — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener.onUpdateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventBoardsListener — INHERITS → gui.shared.utils.listeners_collection.ListenersCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IMarathonEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header.QuestFlagTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.hangar_header — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:12Z | runtime_introspection | Read-only REPL inventory: 366 symbols and 377 relationships.
