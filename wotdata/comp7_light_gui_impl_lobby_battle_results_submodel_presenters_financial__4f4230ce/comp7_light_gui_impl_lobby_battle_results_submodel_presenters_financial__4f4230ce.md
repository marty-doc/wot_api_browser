# comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:06Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Comp7LightCreditsStatisticsPacker", 
    "Comp7LightFinancialReportSubPresenter", 
    "Comp7LightFreeXpDetailsPacker", 
    "Comp7LightXpDetailsPacker", 
    "CrystalsDetailsPacker", 
    "CurrencyRecordsItemModel", 
    "FinancialReportSubPresenter", 
    "GoldStatisticsPacker", 
    "absolute_import"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightCreditsStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFinancialReportSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packBattleResults"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFreeXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightXpDetailsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker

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
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel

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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel", 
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

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_FinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/submodel_presenters/financial_report.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker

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
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors

- Kind: method
- Signature: (cls, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/economics/financial_report_packers.py", 
    "first_line": 148, 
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

- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightCreditsStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFinancialReportSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFinancialReportSubPresenter — INHERITS → gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightFreeXpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7LightXpDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker — INHERITS → gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:06Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
