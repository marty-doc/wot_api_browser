# fun_random.gui.battle_results.sub_presenters.fun_team_stats runtime API

- Module: fun_random.gui.battle_results.sub_presenters.fun_team_stats
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:15Z
- Symbols: 62
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.sub_presenters.fun_team_stats

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BackportContextMenuWindow", 
    "BattleResultsSubPresenter", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "FunRandomTeamStats", 
    "FunTeamStatsModel", 
    "FunTeamStatsSubPresenter", 
    "IConnectionManager", 
    "R", 
    "absolute_import", 
    "createContextMenuData", 
    "dependency", 
    "getPlayerContextMenuArgs", 
    "typing"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.CONTEXT_MENU_HANDLER_TYPE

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PLAYER_MODEL_CLS", 
    "_SORTING_PRIORITIES", 
    "_STATS_EFFICIENCY", 
    "_packEfficiency"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats._packEfficiency

- Kind: method
- Signature: (cls, efficiencyModel, summarizeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "efficiencyModel", 
      "summarizeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_packers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel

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
    "getIsSingleTeamPostbattle", 
    "setAllies", 
    "setEnemies", 
    "setIsSingleTeamPostbattle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAllies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAlliesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemiesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getIsSingleTeamPostbattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setAllies

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setEnemies

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setIsSingleTeamPostbattle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_team_stats_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CONTEXT_MENU_TYPE", 
    "_FunTeamStatsSubPresenter__connectionMgr", 
    "_FunTeamStatsSubPresenter__getBackportContextMenuData", 
    "_FunTeamStatsSubPresenter__getContextMenuArgs", 
    "_FunTeamStatsSubPresenter__onTeamStatsSorted", 
    "_PACKER_CLS", 
    "_getEvents", 
    "createContextMenu", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getBackportContextMenuData

- Kind: method
- Signature: (self, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getContextMenuArgs

- Kind: method
- Signature: (self, databaseID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "databaseID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__onTeamStatsSorted

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_team_stats.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.areaID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.availableHosts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.checkClientServerVersions

- Kind: method
- Signature: (self, clientVersion, serverVersion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.connectionMethod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.disconnect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.initiateConnection

- Kind: method
- Signature: (self, params, password, serverName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isAvailablePeriphery

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isStandalone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.lastLoginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.loginName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryRoutingGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserNameShort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setKickedFromServer

- Kind: method
- Signature: (self, reason, kickReasonType, expiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setLastLogin

- Kind: method
- Signature: (self, email)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setPeripheryRoutingGroup

- Kind: method
- Signature: (self, routingGroup, availableHosts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.stopRetryConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager", 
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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.url

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager"
}

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.createContextMenuData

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

### fun_random.gui.battle_results.sub_presenters.fun_team_stats.getPlayerContextMenuArgs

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

- fun_random.gui.battle_results.sub_presenters.fun_team_stats.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats._packEfficiency (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunRandomTeamStats — INHERITS → gui.battle_results.presenters.packers.team.team_stats_packer.TeamStats (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAllies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getAlliesType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getEnemiesType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.getIsSingleTeamPostbattle (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setAllies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setEnemies (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel.setIsSingleTeamPostbattle (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.team_stats_model.TeamStatsModel (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getBackportContextMenuData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__getContextMenuArgs (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._FunTeamStatsSubPresenter__onTeamStatsSorted (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter._getEvents (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.createContextMenu (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.FunTeamStatsSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.disconnect (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.initiateConnection (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isConnected (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isDisconnected (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.isStandalone (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setLastLogin (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.areaID (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.availableHosts (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.connectionMethod (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.databaseID (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.lastLoginName (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.loginName (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryID (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserName (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager.url (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats.IConnectionManager — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.battle_results.sub_presenters.fun_team_stats — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:15Z | runtime_introspection | Read-only REPL inventory: 62 symbols and 62 relationships.
