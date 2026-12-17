# fun_random.gui.battle_results.sub_presenters.fun_progression runtime API

- Module: fun_random.gui.battle_results.sub_presenters.fun_progression
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:15Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### fun_random.gui.battle_results.sub_presenters.fun_progression

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BattleResultsSubPresenter", 
    "FunAssetPacksMixin", 
    "FunPbsProgressionHelper", 
    "FunPbsUnlimitedProgressionHelper", 
    "FunProgressionSubPresenter", 
    "FunProgressionWatcher", 
    "FunRandomProgressModel", 
    "R", 
    "_RewardsData", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "fillIntsArray", 
    "isFunProgressionUnlimitedTrigger", 
    "namedtuple", 
    "packBonuses", 
    "packStageRewards", 
    "sortFunProgressionBonuses", 
    "typing", 
    "viewitems"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip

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

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip"
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter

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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.addSubPresenter

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getBattleResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.removeSubPacker

- Kind: method
- Signature: (self, subPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter", 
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

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_FunPbsProgressionHelper__getActiveQuests", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests

- Kind: method
- Signature: (self, triggers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._collectProgressionData

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._getBonuses

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ALT_TRIGGER_QUEST_ID", 
    "_COUNTER_ID", 
    "_EXECUTOR_QUEST_ID", 
    "_TRIGGER_QUEST_ID", 
    "_collectProgressionData", 
    "_getBonuses"
  ], 
  "bases": [
    "fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._collectProgressionData

- Kind: method
- Signature: (self, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "progression", 
      "diffStage"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/packers/fun_progression_helpers.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunProgressionSubPresenter__createProgressionHelper", 
    "_FunProgressionSubPresenter__packModel", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getTooltipData", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__createProgressionHelper

- Kind: method
- Signature: (questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__packModel

- Kind: method
- Signature: (self, model, progressionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "progressionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getViewModelType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.packBattleResults

- Kind: method
- Signature: (self, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleResults"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/battle_results/sub_presenters/fun_progression.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressionWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_wrappers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateMethod", 
      "tickMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_mixins.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getAssetsPointer", 
    "getCurrentPoints", 
    "getCurrentStage", 
    "getDescription", 
    "getEarnedPoints", 
    "getHasProgress", 
    "getIsInUnlimitedProgression", 
    "getMaximumPoints", 
    "getMaximumStage", 
    "getPreviousPoints", 
    "getPreviousStage", 
    "getRewards", 
    "getRewardsType", 
    "getStageRequiredCounters", 
    "getStageRequiredCountersType", 
    "setAssetsPointer", 
    "setCurrentPoints", 
    "setCurrentStage", 
    "setDescription", 
    "setEarnedPoints", 
    "setHasProgress", 
    "setIsInUnlimitedProgression", 
    "setMaximumPoints", 
    "setMaximumStage", 
    "setPreviousPoints", 
    "setPreviousStage", 
    "setRewards", 
    "setStageRequiredCounters"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getAssetsPointer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getEarnedPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getHasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getIsInUnlimitedProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousStage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCountersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setAssetsPointer

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setEarnedPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setHasProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setIsInUnlimitedProgression

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousStage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setStageRequiredCounters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/gen/view_models/views/lobby/feature/battle_results/fun_random_progress_model.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_RewardsData(tooltips, bonuses)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonuses", 
    "tooltips"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _RewardsData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _RewardsData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData"
}

### fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.tooltips

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData"
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.fillIntsArray

- Kind: function
- Signature: (numbers, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "numbers", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.isFunProgressionUnlimitedTrigger

- Kind: function
- Signature: (qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/feature/util/fun_helpers.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.packBonuses

- Kind: function
- Signature: (bonuses, showCount, isSpecial)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonuses", 
      "showCount", 
      "isSpecial"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.packStageRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "bonuses", 
      "rewardsModel", 
      "isSpecial", 
      "tooltips"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.sortFunProgressionBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/impl/lobby/common/fun_view_helpers.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.battle_results.sub_presenters.fun_progression.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_progression.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.BattleResultsSubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._FunPbsProgressionHelper__getActiveQuests (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsProgressionHelper — INHERITS → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._collectProgressionData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper._getBonuses (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunPbsUnlimitedProgressionHelper — INHERITS → fun_random.gui.battle_results.packers.fun_progression_helpers._PostbattleProgressionHelper (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__createProgressionHelper (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter._FunProgressionSubPresenter__packModel (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTip (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.createToolTipContent (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.finalize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getTooltipData (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.getViewModelType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter.packBattleResults (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionSubPresenter — INHERITS → gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel._initialize (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getCurrentStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getDescription (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getEarnedPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getHasProgress (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getIsInUnlimitedProgression (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getMaximumStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getPreviousStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewards (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getRewardsType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCounters (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.getStageRequiredCountersType (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setCurrentStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setDescription (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setEarnedPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setHasProgress (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setIsInUnlimitedProgression (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setMaximumStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousPoints (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setPreviousStage (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setRewards (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel.setStageRequiredCounters (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression.FunRandomProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._asdict (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._make (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData — DECLARES_METHOD → fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData._replace (Runtime class dictionary)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.bonuses (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData — DECLARES_PROPERTY → fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData.tooltips (Runtime property descriptor)
- fun_random.gui.battle_results.sub_presenters.fun_progression._RewardsData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.battle_results.sub_presenters.fun_progression — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:15Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 86 relationships.
