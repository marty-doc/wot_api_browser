# comp7_light.gui.impl.lobby.battle_results.states runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:32Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "COMP7_LIGHT_HANGAR_ALIASES", 
    "Comp7LightFinancialReportTab", 
    "Comp7LightFinancialReportTabProto", 
    "Comp7LightLoadingProto", 
    "Comp7LightLoadingState", 
    "Comp7LightLoadingStateWithRetainedCamera", 
    "Comp7LightLoadingWithRetainedCameraProto", 
    "Comp7LightMissionProgressTab", 
    "Comp7LightMissionProgressTabProto", 
    "Comp7LightOverviewTab", 
    "Comp7LightOverviewTabProto", 
    "Comp7LightPostBattleResultsEntryProto", 
    "Comp7LightPostBattleResultsEntryState", 
    "Comp7LightPostBattleResultsProto", 
    "Comp7LightPostBattleResultsState", 
    "Comp7LightTeamScoreTab", 
    "Comp7LightTeamScoreTabProto", 
    "FinancialReportTabProto", 
    "HijackTransition", 
    "IBattleResultsService", 
    "LoadingProto", 
    "LoadingWithRetainedCameraProto", 
    "MissionProgressTabProto", 
    "OverviewTabProto", 
    "PBSSceneSetup", 
    "PLAYER_TEAM_RESULT", 
    "PostBattleResultsEntryProto", 
    "PostBattleResultsProto", 
    "SubScopeSubLayerState", 
    "SubhangarStateGroupConfig", 
    "SubhangarStateGroups", 
    "TeamScoreTabProto", 
    "TransitionType", 
    "ViewKey", 
    "_PBS_SUBHANGAR_GROUPS_BY_SIZE", 
    "_TANK_SIZE_LOWER_BOUNDS", 
    "absolute_import", 
    "dependency", 
    "generatePostBattleStateClasses", 
    "getArenaImage", 
    "partial", 
    "registerStates", 
    "registerTransitions", 
    "selectItemByTankSize", 
    "shouldHijackPBSEntry"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.COMP7_LIGHT_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_LIGHT_BATTLE_RESULTS", 
    "COMP7_LIGHT_LOBBY_HANGAR", 
    "COMP7_LIGHT_PRIME_TIME_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.FinancialReportTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions", 
    "resultsState"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.resultsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions", 
    "resultsState"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.resultsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.MissionProgressTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.OverviewTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7LightPostBattleResultsEntryProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7LightPostBattleResultsProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab"
}

### comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.TeamScoreTabProto"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.FinancialReportTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.HijackTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.HijackTransition"
}

### comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.HijackTransition"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_LoadingProto__battleResults", 
    "_LoadingProto__goToWhenAABBAvailable", 
    "_LoadingProto__hangarSpace", 
    "_LoadingProto__onSpaceAvailable", 
    "_LoadingProto__onSpaceOrVehicleChange", 
    "_getEvents", 
    "_onEntered", 
    "_onExited", 
    "resultsState"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "helpers.events_handler.EventsHandler"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingProto.resultsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_onEntered", 
    "_onExited", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingProto", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.MissionProgressTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleTab"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PBSSceneSetup__hangarSpace", 
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

### comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup"
}

### comp7_light.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFEAT", 
    "DRAW", 
    "ENDED", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PostBattleResultsEntryProto__battleResults", 
    "_PostBattleResultsEntryProto__c11nService", 
    "_PostBattleResultsEntryProto__hangarSpace", 
    "_PostBattleResultsEntryProto__itemsCache", 
    "_PostBattleResultsEntryProto__itemsFactory", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "getSubhangarStateGroupConfig", 
    "goTo", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_PostBattleResultsProto__battleResults", 
    "_PostBattleResultsProto__hangarSpace", 
    "_getView", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "_preventNavigationOutside", 
    "getNavigationDescription", 
    "getSubhangarStateGroupConfig", 
    "getViewKey", 
    "prbDispatcher", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState", 
    "gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider", 
    "gui.battle_results.service.PostBattleResultsStateMixin"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

### comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState"
}

### comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "Comp7PostBattleCommon", 
    "Comp7PostBattleDefeat", 
    "Comp7PostBattleLarge", 
    "Comp7PostBattleMedium", 
    "Comp7PostBattleSmall", 
    "Comp7PostBattleVictory", 
    "Customization", 
    "PersonalMissions", 
    "PetDenStorage", 
    "PostBattleCommon", 
    "PostBattleDefeat", 
    "PostBattleLarge", 
    "PostBattleMedium", 
    "PostBattleSmall", 
    "PostBattleVictory", 
    "VehicleHub", 
    "VehicleHubArmorLargeTank", 
    "VehicleHubArmorMediumTank", 
    "VehicleHubArmorSmallTank", 
    "VehicleHubModulesLargeTank", 
    "VehicleHubModulesMediumTank", 
    "VehicleHubModulesSmallTank", 
    "VehicleHubOverviewLargeTank", 
    "VehicleHubOverviewMediumTank", 
    "VehicleHubOverviewSmallTank", 
    "VehicleHubStatsLargeTank", 
    "VehicleHubStatsMediumTank", 
    "VehicleHubStatsSmallTank", 
    "VehicleHubUpgradesLargeTank", 
    "VehicleHubUpgradesMediumTank", 
    "VehicleHubUpgradesSmallTank", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.TeamScoreTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.states.generatePostBattleStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.states.getArenaImage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.states.partial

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

### comp7_light.gui.impl.lobby.battle_results.states.registerStates

- Kind: function
- Signature: (lsm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.states.registerTransitions

- Kind: function
- Signature: (lsm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.states.selectItemByTankSize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.battle_results.states.shouldHijackPBSEntry

- Kind: function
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

- comp7_light.gui.impl.lobby.battle_results.states.COMP7_LIGHT_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto — INHERITS → gui.impl.lobby.battle_results.states.FinancialReportTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTab — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightFinancialReportTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto — INHERITS → gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera.resultsState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingStateWithRetainedCamera — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState.resultsState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingState — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightLoadingWithRetainedCameraProto — INHERITS → gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto — INHERITS → gui.impl.lobby.battle_results.states.MissionProgressTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTab — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightMissionProgressTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto — INHERITS → gui.impl.lobby.battle_results.states.OverviewTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTab — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightOverviewTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto — INHERITS → gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryState — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsEntryProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto — INHERITS → gui.impl.lobby.battle_results.states.PostBattleResultsProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsState — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightPostBattleResultsProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto — INHERITS → gui.impl.lobby.battle_results.states.TeamScoreTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.entryState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab.loadingState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTab — INHERITS → comp7_light.gui.impl.lobby.battle_results.states.Comp7LightTeamScoreTabProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.FinancialReportTabProto — INHERITS → gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.HijackTransition — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.execute (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.HijackTransition — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.LoadingProto.resultsState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingProto — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — INHERITS → gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.MissionProgressTabProto — INHERITS → gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.OverviewTabProto — INHERITS → gui.impl.lobby.battle_results.states.PostBattleTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PBSSceneSetup — INHERITS → gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — INHERITS → gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.PostBattleResultsProto — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.SubhangarStateGroups — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.TeamScoreTabProto — INHERITS → gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.states — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:42Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 118 relationships.
