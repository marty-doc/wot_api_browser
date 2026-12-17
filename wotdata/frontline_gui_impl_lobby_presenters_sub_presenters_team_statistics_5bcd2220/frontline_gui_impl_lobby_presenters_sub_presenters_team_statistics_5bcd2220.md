# frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics runtime API

- Module: frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:27Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BackportContextMenuWindow", 
    "BattleResultsSubPresenter", 
    "BattleTeamStatsModel", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "FrontlineTeamEfficiency", 
    "FrontlineTeamStatisticsSubPresenter", 
    "IConnectionManager", 
    "R", 
    "absolute_import", 
    "createContextMenuData", 
    "dependency", 
    "getPlayerContextMenuArgs", 
    "typing"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.ARENA_BONUS_TYPE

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

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPacker"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subPacker"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/battle_results_sub_presenter.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getAllies", 
    "getAlliesType", 
    "getEnemies", 
    "getEnemiesType", 
    "getSortingColumn", 
    "setAllies", 
    "setEnemies", 
    "setSortingColumn"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAllies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAlliesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemiesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getSortingColumn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setAllies

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setEnemies

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setSortingColumn

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_team_stats_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PLAYER_INFO_PACKER", 
    "_PLAYER_MODEL_CLS", 
    "_packSortingParams", 
    "getAdditionalStatModel", 
    "packModel", 
    "packPlayer", 
    "packVehStatistics"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._packSortingParams

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.getAdditionalStatModel

- Kind: method
- Signature: (cls, isTeamAttacker, key, val1, val2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "isTeamAttacker", 
      "key", 
      "val1", 
      "val2"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packPlayer

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerModel", 
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packVehStatistics

- Kind: method
- Signature: (cls, playerModel, summarizeInfo, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "playerModel", 
      "summarizeInfo", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/frontline_presenters_packers.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_FrontlineTeamStatisticsSubPresenter__connectionMgr", 
    "_FrontlineTeamStatisticsSubPresenter__getContextMenuArgs", 
    "_FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs

- Kind: method
- Signature: (self, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/team_statistics.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clientVersion", 
      "serverVersion"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "password", 
      "serverName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "reason", 
      "kickReasonType", 
      "expiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "email"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "routingGroup", 
      "availableHosts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/connection_mgr.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.getPlayerContextMenuArgs

- Kind: function
- Signature: (reusable, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "reusable", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/pbs_helpers/team_stats_helpers.py", 
    "first_line": 41, 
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

- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAllies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getAlliesType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getEnemiesType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.getSortingColumn (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setAllies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setEnemies (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel.setSortingColumn (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.BattleTeamStatsModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency._packSortingParams (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.getAdditionalStatModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packPlayer (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency.packVehStatistics (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamEfficiency — INHERITS → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._FrontlineTeamStatisticsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter._getEvents (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.FrontlineTeamStatisticsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.disconnect (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.initiateConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isConnected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isDisconnected (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.isStandalone (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setLastLogin (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.areaID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.availableHosts (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.connectionMethod (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.databaseID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.lastLoginName (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.loginName (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryID (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserName (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager.url (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics — IMPORTS → helpers.dependency (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.sub_presenters.team_statistics — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:27Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 63 relationships.
