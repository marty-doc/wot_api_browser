# comp7.gui.impl.lobby.battle_results.states runtime API

- Module: comp7.gui.impl.lobby.battle_results.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:56:39Z
- Symbols: 120
- Resources: 0

## Runtime symbols

### comp7.gui.impl.lobby.battle_results.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "COMP7_HANGAR_ALIASES", 
    "Comp7FinancialReportTab", 
    "Comp7FinancialReportTabProto", 
    "Comp7LoadingProto", 
    "Comp7LoadingState", 
    "Comp7LoadingStateWithRetainedCamera", 
    "Comp7LoadingWithRetainedCameraProto", 
    "Comp7MissionProgressTab", 
    "Comp7MissionProgressTabProto", 
    "Comp7OverviewTab", 
    "Comp7OverviewTabProto", 
    "Comp7PostBattleResultsEntryProto", 
    "Comp7PostBattleResultsEntryState", 
    "Comp7PostBattleResultsProto", 
    "Comp7PostBattleResultsState", 
    "Comp7TeamScoreTab", 
    "Comp7TeamScoreTabProto", 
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
    "_COMP7_BONUS_TYPE_RANGE", 
    "_COMP7_PBS_SUBHANGAR_GROUPS_BY_SIZE", 
    "_TANK_SIZE_LOWER_BOUNDS", 
    "_getReusable", 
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

### comp7.gui.impl.lobby.battle_results.states.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### comp7.gui.impl.lobby.battle_results.states.COMP7_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.FinancialReportTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions", 
    "resultsState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.resultsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerTransitions", 
    "resultsState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.resultsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7LoadingWithRetainedCameraProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/states.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.MissionProgressTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.OverviewTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7PostBattleResultsEntryProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/states.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 83, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7PostBattleResultsProto__battleResults", 
    "getSubhangarStateGroupConfig"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleResultsProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/states.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 83, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "entryState", 
    "loadingState", 
    "registerTransitions"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.entryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.loadingState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab"
}

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.TeamScoreTabProto"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.FinancialReportTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.HijackTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.HijackTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.HijackTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.HijackTransition.getPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.HijackTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/transitions.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "needToShowUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "iconType", 
      "sortDirection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.IBattleResultsService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaUniqueID", 
      "rating"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_results.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingProto.resultsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingProto"
}

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.MissionProgressTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.OverviewTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.states.PostBattleTab"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.OverviewTabProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.OverviewTabProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PBSSceneSetup__hangarSpace", 
    "moveCamera", 
    "moveCameraFailed"
  ], 
  "bases": [
    "gui.subhangar.subhangar_state_groups.CameraMover"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera

- Kind: method
- Signature: (self, cameraManager, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cameraManager", 
      "cameraName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "arenaUniqueID", 
      "bonusType", 
      "tabStateId"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto"
}

### comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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

### comp7.gui.impl.lobby.battle_results.states.TeamScoreTabProto

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.battle_results.states.BlurredResultTab"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.TransitionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### comp7.gui.impl.lobby.battle_results.states.ViewKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

### comp7.gui.impl.lobby.battle_results.states._getReusable

- Kind: function
- Signature: (battleResultsService, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "battleResultsService", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/states.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.generatePostBattleStateClasses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "parentStateCls", 
      "entryStateProto", 
      "loadingProto", 
      "loadingWithRetainedCameraProto", 
      "resultsProto", 
      "overviewProto", 
      "teamScoreProto", 
      "missionProgressProto", 
      "financialReportProto"
    ], 
    "code_flags": 3, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.getArenaImage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "geometryName", 
      "subdir"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.impl.lobby.battle_results.states.registerStates

- Kind: function
- Signature: (lsm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lsm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/states.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.registerTransitions

- Kind: function
- Signature: (lsm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lsm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/battle_results/states.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.selectItemByTankSize

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankSizeLowerBounds", 
      "items", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/subhangar/subhangar_observer.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.impl.lobby.battle_results.states.shouldHijackPBSEntry

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "targetStateClass"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/states.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.gui.impl.lobby.battle_results.states.COMP7_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto — INHERITS → gui.impl.lobby.battle_results.states.FinancialReportTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTab — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7FinancialReportTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto — INHERITS → gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera.resultsState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingStateWithRetainedCamera — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState.resultsState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingState — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7LoadingProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7LoadingWithRetainedCameraProto — INHERITS → gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto — INHERITS → gui.impl.lobby.battle_results.states.MissionProgressTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTab — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7MissionProgressTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto — INHERITS → gui.impl.lobby.battle_results.states.OverviewTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTab — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7OverviewTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto — INHERITS → gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryState — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsEntryProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto — INHERITS → gui.impl.lobby.battle_results.states.PostBattleResultsProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsState — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7PostBattleResultsProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto — INHERITS → gui.impl.lobby.battle_results.states.TeamScoreTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.entryState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab.loadingState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTab — INHERITS → comp7.gui.impl.lobby.battle_results.states.Comp7TeamScoreTabProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.FinancialReportTabProto — INHERITS → gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.HijackTransition — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.HijackTransition.execute (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.HijackTransition — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.HijackTransition — INHERITS → gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.clear (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getResultsVO (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.init (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.postResult (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestEmblem (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.requestResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__goToWhenAABBAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingProto._LoadingProto__onSpaceOrVehicleChange (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingProto._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.LoadingProto.resultsState (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingProto — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — INHERITS → gui.impl.lobby.battle_results.states.LoadingProto (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.LoadingWithRetainedCameraProto — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.MissionProgressTabProto — INHERITS → gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.OverviewTabProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.OverviewTabProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.OverviewTabProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.OverviewTabProto.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.OverviewTabProto — INHERITS → gui.impl.lobby.battle_results.states.PostBattleTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCamera (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup.moveCameraFailed (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PBSSceneSetup — INHERITS → gui.subhangar.subhangar_state_groups.CameraMover (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PLAYER_TEAM_RESULT — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.goTo (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsEntryProto — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getView (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto._preventNavigationOutside (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getSubhangarStateGroupConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.getViewKey (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — DECLARES_PROPERTY → comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto.prbDispatcher (Runtime property descriptor)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — INHERITS → gui.battle_results.service.PostBattleResultsStateMixin (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.PostBattleResultsProto — INHERITS → gui.subhangar.subhangar_state_groups.SubhangarStateGroupConfigProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — DECLARES_METHOD → comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.states.SubScopeSubLayerState — INHERITS → gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroupConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.SubhangarStateGroups — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.TeamScoreTabProto — INHERITS → gui.impl.lobby.battle_results.states.BlurredResultTab (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.TransitionType — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.ViewKey — INHERITS → gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.states — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:56:39Z | runtime_introspection | Read-only REPL inventory: 120 symbols and 117 relationships.
