# comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress runtime API

- Module: comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:04Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "BattleQuestUIDataPacker", 
    "CommonBattleQuestProgressModel", 
    "CommonBattleQuestsProgressModel", 
    "Comp7LightProgressionQuestsPresenter", 
    "EventStatus", 
    "ExtendedTextTooltip", 
    "IProgressionCategoryPresenter", 
    "MAX_BONUS_LIMIT", 
    "R", 
    "TokenUIDataPacker", 
    "ViewComponent", 
    "absolute_import", 
    "args2params", 
    "conditions", 
    "constants", 
    "getBattleResults", 
    "getComp7LightBonusPacker", 
    "getReceivedTokensInfo", 
    "packBonusesWithActualTokensConvertion", 
    "showComp7LightProgressionView"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusModels", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "packedBonuses", 
      "showCount"
    ], 
    "code_flags": 79, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusPacker", 
    "_packBonusConds", 
    "_packBonuses", 
    "_packDefaultConds", 
    "_packModel", 
    "_packPostBattleConds", 
    "getTooltipData", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonusConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonuses

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packDefaultConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packPostBattleConds

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getAvailable", 
    "getCurrentCompletionCount", 
    "getDefaultMaxCompletionCount", 
    "getGuiDisabled", 
    "getHidden", 
    "getIcon", 
    "getMaxCompletionCount", 
    "getNavigationEnabled", 
    "setAvailable", 
    "setCurrentCompletionCount", 
    "setDefaultMaxCompletionCount", 
    "setGuiDisabled", 
    "setHidden", 
    "setIcon", 
    "setMaxCompletionCount", 
    "setNavigationEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.quest_model.QuestModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setHidden

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quest_progress_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getCommonQuests", 
    "getCommonQuestsType", 
    "onNavigate", 
    "setCommonQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quests_progress_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quests_progress_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quests_progress_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/common_battle_quests_progress_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_Comp7LightProgressionQuestsPresenter__createModel", 
    "_Comp7LightProgressionQuestsPresenter__getTooltipData", 
    "_Comp7LightProgressionQuestsPresenter__onNavigate", 
    "_PLUGIN_PATH", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel

- Kind: method
- Signature: (self, event, pCur, pPrev, isCompleted, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "event", 
      "pCur", 
      "pPrev", 
      "isCompleted", 
      "questTokensConvertion", 
      "questTokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/battle_results/missions_progress/comp7_light_progression_quests_progress.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ACTIVE", 
    "DONE", 
    "LOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/tooltips/extended_text_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/progression_presenter_interface.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.MAX_BONUS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.EventUIDataPacker"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker.pack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/events.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent"
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.args2params

- Kind: function
- Signature: (*types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gui_decorators.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.getBattleResults

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.getComp7LightBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/comp7_light_packers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.getReceivedTokensInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.packBonusesWithActualTokensConvertion

- Kind: function
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "pCur", 
      "model", 
      "event", 
      "questTokensConvertion", 
      "questTokensCount", 
      "tooltipData", 
      "bonusPacker"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/rewards_helper.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.showComp7LightProgressionView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/shared/event_dispatcher.py", 
    "first_line": 20, 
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

- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._getBonusPacker (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonusConds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packDefaultConds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker._packPostBattleConds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.getTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.BattleQuestUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getCurrentCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getDefaultMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getGuiDisabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getHidden (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.getNavigationEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setCurrentCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setDefaultMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setGuiDisabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setHidden (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setMaxCompletionCount (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel.setNavigationEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestProgressModel — INHERITS → gui.impl.gen.view_models.common.missions.quest_model.QuestModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.getCommonQuestsType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel.setCommonQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.CommonBattleQuestsProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__createModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__getTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._Comp7LightProgressionQuestsPresenter__onNavigate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter._updateProgress (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getPathToResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.getViewAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.Comp7LightProgressionQuestsPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.EventStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.TokenUIDataPacker — INHERITS → gui.shared.missions.packers.events.EventUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._constructChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._getRoot (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._initChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._registerChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._setChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_METHOD → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependencies (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent.dependents (Runtime property descriptor)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress — IMPORTS → constants (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.battle_results.missions_progress.comp7_light_progression_quests_progress — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:04Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 88 relationships.
