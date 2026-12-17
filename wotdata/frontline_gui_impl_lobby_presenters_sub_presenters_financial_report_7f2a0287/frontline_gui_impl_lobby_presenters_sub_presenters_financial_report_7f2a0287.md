# frontline.gui.impl.lobby.presenters.sub_presenters.financial_report runtime API

- Module: frontline.gui.impl.lobby.presenters.sub_presenters.financial_report
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:27Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BattleFinancialReportModel", 
    "BattleResultsSubPresenter", 
    "CurrencyRecordsItemModel", 
    "FrontlineCreditsStatisticsPacker", 
    "FrontlineCrystalsDetailsPacker", 
    "FrontlineFinancialReportSubPresenter", 
    "FrontlineFreeXpDetailsPacker", 
    "FrontlineGoldStatisticsPacker", 
    "FrontlineXpDetailsPacker", 
    "VEHICLE_TAGS", 
    "VehicleFinancialReportModel", 
    "absolute_import", 
    "events", 
    "fillVehicleModel", 
    "typing"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "PLAYER_RANK_XP", 
    "_initialize", 
    "getHasAnyPremium", 
    "getHasWotPlus", 
    "getVehiclesFinancialStats", 
    "getVehiclesFinancialStatsType", 
    "setHasAnyPremium", 
    "setHasWotPlus", 
    "setVehiclesFinancialStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasAnyPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStatsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasAnyPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasWotPlus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setVehiclesFinancialStats

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/battle_financial_report_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter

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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter", 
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

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 81, 
  "attribute_names": [
    "ACHIEVEMENT_CREDITS", 
    "ACHIEVEMENT_FREE_XP", 
    "ACHIEVEMENT_XP", 
    "ADDITIONAL_BONUS_FREE_XP", 
    "ADDITIONAL_BONUS_XP", 
    "AFK_VIOLATION", 
    "AOGAS_FACTOR", 
    "AUTO_EQUIP_CREDITS", 
    "AUTO_EQUIP_CRYSTALS", 
    "AUTO_LOAD_CREDITS", 
    "AUTO_REPAIR_CREDITS", 
    "BASE_EARNED_CREDITS", 
    "BATTLE_PAYMENTS_CREDITS", 
    "BOOSTERS_CREDITS", 
    "BOOSTERS_FREE_XP", 
    "BOOSTERS_XP", 
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "DESERTER_VIOLATION", 
    "EVENT_CRYSTALS", 
    "EVENT_FREE_XP", 
    "EVENT_PAYMENTS_CREDITS", 
    "EVENT_XP", 
    "FIRST_WIN_FREE_XP", 
    "FIRST_WIN_XP", 
    "FREE_XP", 
    "FREE_XP_PIGGY_BANK", 
    "FRIENDLY_FIRE_COMPENSATION_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_XP", 
    "GOLD", 
    "GOLD_EVENT_PAYMENTS", 
    "GOLD_PIGGY_BANK", 
    "HOLIDAY_OPS_CREDITS", 
    "HOLIDAY_OPS_FREE_XP", 
    "HOLIDAY_OPS_XP", 
    "IGR_BONUS_FREE_XP", 
    "IGR_BONUS_XP", 
    "INTERMEDIATE_TOTAL_CREDITS", 
    "INTERMEDIATE_TOTAL_GOLD", 
    "MILITARY_MANEUVERS_FREE_XP", 
    "ORIGINAL_CRYSTALS", 
    "ORIGINAL_FREE_XP", 
    "ORIGINAL_XP", 
    "PET_SYSTEM_BONUS_CREDITS", 
    "PET_SYSTEM_BONUS_XP", 
    "PIGGY_BANK_CREDITS", 
    "PREMIUM_VEHICLE_FREE_XP", 
    "PREMIUM_VEHICLE_XP", 
    "REFERRAL_BONUS_CREDITS", 
    "REFERRAL_BONUS_XP", 
    "SQUAD_BONUS_CREDITS", 
    "SQUAD_BONUS_XP", 
    "SQUAD_PENALTY_XP", 
    "SUICIDE_VIOLATION", 
    "TACTICAL_TRAINING_XP", 
    "TOTAL_CREDITS", 
    "TOTAL_CRYSTALS", 
    "TOTAL_FREE_XP", 
    "TOTAL_GOLD", 
    "TOTAL_XP", 
    "WOT_PLUS_BONUS_CREDITS", 
    "WOT_PLUS_BONUS_FREE_XP", 
    "WOT_PLUS_BONUS_XP", 
    "WOT_PLUS_PRO_BOOST_CREDITS", 
    "WOT_PLUS_PRO_BOOST_FREE_XP", 
    "WOT_PLUS_PRO_BOOST_XP", 
    "XP_COST", 
    "_initialize", 
    "getBaseValue", 
    "getCurrencyType", 
    "getDetailedItemRecords", 
    "getDetailedItemRecordsType", 
    "getParamName", 
    "getPremiumValue", 
    "setBaseValue", 
    "setCurrencyType", 
    "setDetailedItemRecords", 
    "setParamName", 
    "setPremiumValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setParamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/currency_records_item_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getVehBattleResultsModel", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel

- Kind: method
- Signature: (self, vehicle, battleResults, vehIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "battleResults", 
      "vehIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/financial_report_packers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsGeneralInfo", 
    "getVehicleType", 
    "setIsGeneralInfo", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.financial_report_model.FinancialReportModel"
  ]
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_financial_report_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getIsGeneralInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_financial_report_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_financial_report_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.setIsGeneralInfo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/gui/impl/gen/view_models/views/lobby/views/post_battle_results_view/vehicle_financial_report_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel"
}

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.fillVehicleModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "vehicleItem", 
      "tags"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/vehicle_model_helpers.py", 
    "first_line": 16, 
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

- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasAnyPremium (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasWotPlus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStatsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasAnyPremium (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasWotPlus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setVehiclesFinancialStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker — INHERITS → frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getIsGeneralInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getVehicleType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel — DECLARES_METHOD → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.setIsGeneralInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel — DECLARES_PROPERTY → frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.vehicle (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_results.financial_report_model.FinancialReportModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report — IMPORTS → gui.shared.events (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:27Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 58 relationships.
