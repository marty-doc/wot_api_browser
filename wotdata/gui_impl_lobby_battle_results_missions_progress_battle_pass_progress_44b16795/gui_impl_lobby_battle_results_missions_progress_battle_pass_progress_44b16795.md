# gui.impl.lobby.battle_results.missions_progress.battle_pass_progress runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.battle_pass_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:49Z
- Symbols: 296
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AdditionalBattlePassRewardsTooltip", 
    "AdditionalRewardsTooltipModel", 
    "BattlePassConsts", 
    "BattlePassProgressModel", 
    "BattlePassProgressPresenter", 
    "EXTERNAL_POINTS_LABELS_MAP", 
    "IBattlePassController", 
    "IProgressionCategoryPresenter", 
    "IWotPlusController", 
    "NON_CHAPTER_ID", 
    "R", 
    "UserListModel", 
    "ViewComponent", 
    "WOTP_REQUESTER_NAME", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getBattleResults", 
    "isPostProgressionChapter", 
    "isWotPlusBattlePassAvailableForAnyTier", 
    "packBonusModelAndTooltipData", 
    "showBattlePass", 
    "typing"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip._onLoading

- Kind: method
- Signature: (self, packedBonuses, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "packedBonuses"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getBonus", 
    "getBonusType", 
    "getDescription", 
    "getDescriptionCount", 
    "getHeaderCount", 
    "getHeaderText", 
    "setBonus", 
    "setDescription", 
    "setDescriptionCount", 
    "setHeaderCount", 
    "setHeaderText"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getDescriptionCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getHeaderCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getHeaderText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setDescriptionCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setHeaderCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setHeaderText

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tooltips/additional_rewards_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getAvailablePoints", 
    "getBattlePassComplete", 
    "getBonusCapPoints", 
    "getBpTopExternalPoints", 
    "getBpTopExternalPointsType", 
    "getBpTopPoints", 
    "getCurrentChapterID", 
    "getCurrentFreeAwards", 
    "getCurrentFreeAwardsType", 
    "getCurrentLevel", 
    "getCurrentLevelPoints", 
    "getCurrentPaidAwards", 
    "getCurrentPaidAwardsType", 
    "getExtraChapter", 
    "getHasBattlePass", 
    "getHolidayBattlePass", 
    "getLevelMax", 
    "getLevelReached", 
    "getLevelsInPostProgression", 
    "getLevelsInPreviousChapter", 
    "getMaxLevelPoints", 
    "getNavigationEnabled", 
    "getPointsAux", 
    "getPointsDiff", 
    "getPreviousChapterBought", 
    "getPreviousChapterID", 
    "getPreviousFreeAwards", 
    "getPreviousFreeAwardsType", 
    "getPreviousLevel", 
    "getPreviousMaxLevelPoints", 
    "getPreviousPaidAwards", 
    "getPreviousPaidAwardsType", 
    "getQuestPoints", 
    "onNavigate", 
    "setAvailablePoints", 
    "setBattlePassComplete", 
    "setBonusCapPoints", 
    "setBpTopExternalPoints", 
    "setBpTopPoints", 
    "setCurrentChapterID", 
    "setCurrentFreeAwards", 
    "setCurrentLevel", 
    "setCurrentLevelPoints", 
    "setCurrentPaidAwards", 
    "setExtraChapter", 
    "setHasBattlePass", 
    "setHolidayBattlePass", 
    "setLevelMax", 
    "setLevelReached", 
    "setLevelsInPostProgression", 
    "setLevelsInPreviousChapter", 
    "setMaxLevelPoints", 
    "setNavigationEnabled", 
    "setPointsAux", 
    "setPointsDiff", 
    "setPreviousChapterBought", 
    "setPreviousChapterID", 
    "setPreviousFreeAwards", 
    "setPreviousLevel", 
    "setPreviousMaxLevelPoints", 
    "setPreviousPaidAwards", 
    "setQuestPoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getAvailablePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBattlePassComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBonusCapPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBpTopExternalPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBpTopExternalPointsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBpTopPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentFreeAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentFreeAwardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentLevelPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentPaidAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentPaidAwardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getHasBattlePass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getHolidayBattlePass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelsInPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelsInPreviousChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getMaxLevelPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getNavigationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPointsAux

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPointsDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousChapterBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousFreeAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousFreeAwardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousMaxLevelPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousPaidAwards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousPaidAwardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getQuestPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setAvailablePoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBattlePassComplete

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBonusCapPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBpTopExternalPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBpTopPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentFreeAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentLevelPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentPaidAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setExtraChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setHasBattlePass

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setHolidayBattlePass

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelMax

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelReached

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelsInPostProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelsInPreviousChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setMaxLevelPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setNavigationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPointsAux

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPointsDiff

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousChapterBought

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousFreeAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousMaxLevelPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousPaidAwards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setQuestPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_results/progression/battle_pass_progress_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_BattlePassProgressPresenter__battlePassController", 
    "_BattlePassProgressPresenter__onNavigate", 
    "_BattlePassProgressPresenter__onSeasonStateChanged", 
    "_BattlePassProgressPresenter__onSettingsChange", 
    "_BattlePassProgressPresenter__packAwards", 
    "_BattlePassProgressPresenter__packBattlePassProgress", 
    "_BattlePassProgressPresenter__packExternalPoints", 
    "_BattlePassProgressPresenter__wotPlusController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getTooltipData", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__onSeasonStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__onSettingsChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__packAwards

- Kind: method
- Signature: (self, progress, currentChapter, level, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "progress", 
      "currentChapter", 
      "level", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__packBattlePassProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__packExternalPoints

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_decorators.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_decorators.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_results/missions_progress/battle_pass_progress.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter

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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.NON_CHAPTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_UserListModel__onItemClicked", 
    "_UserListModel__onSelectionChanged", 
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "addArray", 
    "addBool", 
    "addNumber", 
    "addReal", 
    "addSelectedIndex", 
    "addString", 
    "addViewModel", 
    "clearItems", 
    "findIndexes", 
    "findItems", 
    "getItem", 
    "getItemsLength", 
    "getSelectedItem", 
    "getSelectedItems", 
    "invalidate", 
    "onUserItemClicked", 
    "onUserSelectionChanged", 
    "removeItemByIndex", 
    "removeItemByIndexes", 
    "removeSelectedIndexes", 
    "reserve"
  ], 
  "bases": [
    "gui.impl.gen.view_models.ui_kit.list_model.ListModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel._UserListModel__onItemClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel._UserListModel__onSelectionChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addArray

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addBool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addReal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addSelectedIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addString

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addViewModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "isSelected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.clearItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.findIndexes

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.findItems

- Kind: method
- Signature: (self, predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getItem

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getItemsLength

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getSelectedItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getSelectedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.removeItemByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.removeItemByIndexes

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.removeSelectedIndexes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/user_list_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent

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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent", 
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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.WOTP_REQUESTER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.createBackportTooltipDecorator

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
    "filename": "scripts/client/gui/battle_pass/battle_pass_decorators.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.createTooltipContentDecorator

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
    "filename": "scripts/client/gui/battle_pass/battle_pass_decorators.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.getBattleResults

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

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.isWotPlusBattlePassAvailableForAnyTier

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
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_wot_plus.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.showBattlePass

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalBattlePassRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getBonusType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.getHeaderText (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setDescriptionCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel.setHeaderText (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.AdditionalRewardsTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getAvailablePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBattlePassComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBonusCapPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBpTopExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBpTopExternalPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getBpTopPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentFreeAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentFreeAwardsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentPaidAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getCurrentPaidAwardsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getHasBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getHolidayBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelMax (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelReached (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelsInPostProgression (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getLevelsInPreviousChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getMaxLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPointsAux (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPointsDiff (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousChapterBought (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousFreeAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousFreeAwardsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousMaxLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousPaidAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getPreviousPaidAwardsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.getQuestPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setAvailablePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBattlePassComplete (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBonusCapPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBpTopExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setBpTopPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentFreeAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setCurrentPaidAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setHasBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setHolidayBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelMax (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelReached (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelsInPostProgression (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setLevelsInPreviousChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setMaxLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPointsAux (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPointsDiff (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousChapterBought (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousFreeAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousMaxLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setPreviousPaidAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel.setQuestPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__onSeasonStateChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__packAwards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__packBattlePassProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._BattlePassProgressPresenter__packExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.BattlePassProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel._UserListModel__onItemClicked (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel._UserListModel__onSelectionChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addSelectedIndex (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addString (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.clearItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.findIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.findItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getItemsLength (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getSelectedItem (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.getSelectedItems (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.removeItemByIndex (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.removeItemByIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.removeSelectedIndexes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.UserListModel — INHERITS → gui.impl.gen.view_models.ui_kit.list_model.ListModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.battle_pass_progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:49Z | runtime_introspection | Read-only REPL inventory: 296 symbols and 289 relationships.
