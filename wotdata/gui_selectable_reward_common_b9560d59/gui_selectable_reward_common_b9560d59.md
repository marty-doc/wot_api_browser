# gui.selectable_reward.common runtime API

- Module: gui.selectable_reward.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:42Z
- Symbols: 213
- Resources: 0

## Runtime symbols

### gui.selectable_reward.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BattleMattersOfferProcessor", 
    "BattleMattersSelectableRewardManager", 
    "BattlePassSelectableRewardManager", 
    "EpicSelectableRewardManager", 
    "FEATURE_TO_PREFIX", 
    "Features", 
    "IBattleMattersController", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "IWinbackController", 
    "OfferEventData", 
    "OfferGift", 
    "RankedSelectableRewardManager", 
    "ReceiveMultipleOfferGiftsProcessor", 
    "ReceiveOfferGiftProcessor", 
    "SelectableBonus", 
    "SelectableRewardManager", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "WinbackMultipleOfferProcessor", 
    "WinbackSelectableRewardManager", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "first", 
    "logging", 
    "makeError", 
    "partial", 
    "typing"
  ]
}

### gui.selectable_reward.common.BattleMattersOfferProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleMattersOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor"
  ]
}

### gui.selectable_reward.common.BattleMattersOfferProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.BattleMattersOfferProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.BattleMattersSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SINGLE_GIFT_PROCESSOR", 
    "_battleMattersController", 
    "getBonusOffer", 
    "getTabTooltipData", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.selectable_reward.common.BattleMattersSelectableRewardManager.getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.BattleMattersSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.BattleMattersSelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.BattleMattersSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.BattlePassSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEATURE", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.selectable_reward.common.BattlePassSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.BattlePassSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.EpicSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_FEATURE", 
    "getSelectableBonuses", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.selectable_reward.common.EpicSelectableRewardManager.getSelectableBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.EpicSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.EpicSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.EpicSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EPIC", 
    "RANKED", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.selectable_reward.common.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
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

### gui.selectable_reward.common.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IBattleMattersController"
}

### gui.selectable_reward.common.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.selectable_reward.common.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

### gui.selectable_reward.common.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

### gui.selectable_reward.common.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IItemsCache"
}

### gui.selectable_reward.common.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.selectable_reward.common.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider"
}

### gui.selectable_reward.common.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.selectable_reward.common.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

### gui.selectable_reward.common.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

### gui.selectable_reward.common.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.IWinbackController"
}

### gui.selectable_reward.common.OfferEventData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_data", 
    "_id", 
    "_itemsCache", 
    "_langCode", 
    "_offersProvider", 
    "_receivedGifts", 
    "_tokensCache", 
    "availableGifts", 
    "availableGiftsCount", 
    "availableTokens", 
    "cdnBannerLogoPath", 
    "cdnGiftsBackgroundPath", 
    "cdnGiftsTokenImgPath", 
    "cdnLocFilePath", 
    "cdnLogoPath", 
    "cdnSignBigImgPath", 
    "cdnSignSmallImgPath", 
    "clicksCount", 
    "expiration", 
    "getAllGifts", 
    "getFinishTime", 
    "getFinishTimeLeft", 
    "getFirstGift", 
    "getGift", 
    "getGiftAvailableCount", 
    "giftToken", 
    "giftTokenCount", 
    "id", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isOutOfDate", 
    "isOutOfLimit", 
    "priority", 
    "showBanner", 
    "showInGUI", 
    "showPrice", 
    "showWhenZeroCurrency", 
    "token"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.selectable_reward.common.OfferEventData._receivedGifts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData._tokensCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.availableGifts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.availableGiftsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.availableTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.cdnBannerLogoPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.cdnGiftsBackgroundPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.cdnGiftsTokenImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.cdnLocFilePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.cdnLogoPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.cdnSignBigImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.cdnSignSmallImgPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.clicksCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.expiration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.getAllGifts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.OfferEventData.getFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.OfferEventData.getFinishTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.OfferEventData.getFirstGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.OfferEventData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.OfferEventData.getGift

- Kind: method
- Signature: (self, giftID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.OfferEventData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "giftID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.OfferEventData.getGiftAvailableCount

- Kind: method
- Signature: (self, giftID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.OfferEventData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "giftID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.OfferEventData.giftToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.giftTokenCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.isOfferAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.isOfferUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.isOutOfDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.isOutOfLimit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.showBanner

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.showInGUI

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.showPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.showWhenZeroCurrency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferEventData.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferEventData"
}

### gui.selectable_reward.common.OfferGift

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_langCode", 
    "bonus", 
    "bonusType", 
    "bonuses", 
    "buttonLabel", 
    "cdnIconPath", 
    "cdnImagePath", 
    "cdnLocFilePath", 
    "description", 
    "fromCdn", 
    "giftCount", 
    "highlight", 
    "icon", 
    "id", 
    "inventoryCount", 
    "isDisabled", 
    "isVehicle", 
    "isWithSlotBonus", 
    "limit", 
    "nationFlag", 
    "price", 
    "rawBonuses", 
    "rentType", 
    "rentValue", 
    "title"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.selectable_reward.common.OfferGift.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.bonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.buttonLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.cdnIconPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.cdnImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.cdnLocFilePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.fromCdn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.giftCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.highlight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.isVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.isWithSlotBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.limit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.OfferGift", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/offers/events_data.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.OfferGift.nationFlag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.rawBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.rentType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.rentValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.OfferGift.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.OfferGift"
}

### gui.selectable_reward.common.RankedSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_FEATURE", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.selectable_reward.common.RankedSelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.RankedSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ERROR_CODE_MULTI_ERROR", 
    "ERROR_DEFAULT_KEY", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.ReceiveOfferGiftProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.selectable_reward.common.ReceiveOfferGiftProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.ReceiveOfferGiftProcessor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.ReceiveOfferGiftProcessor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.ReceiveOfferGiftProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.ReceiveOfferGiftProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.ReceiveOfferGiftProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "formatValue", 
    "getLightViewModelData", 
    "getType", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.selectable_reward.common.SelectableBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableBonus.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_FEATURE", 
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_SINGLE_GIFT_PROCESSOR", 
    "_SelectableRewardManager__isAvailableBonus", 
    "_SelectableRewardManager__itemsCache", 
    "_SelectableRewardManager__offersDataProvider", 
    "_getBonusOffer", 
    "_getBonusOfferToken", 
    "_getFeatureTokens", 
    "_getGiftTokenFromOffer", 
    "_iterAvailableTokens", 
    "_packTokenData", 
    "chooseReward", 
    "chooseRewards", 
    "defaultGiftExtractor", 
    "getAvailableSelectableBonuses", 
    "getBonusOptions", 
    "getBonusReceivedOptions", 
    "getRemainedChoices", 
    "getRemainedChoicesForFeature", 
    "getSelectableBonuses", 
    "getTabTooltipData", 
    "giftBonusesExtractor", 
    "giftRawBonusesExtractor", 
    "isFeatureReward"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus

- Kind: method
- Signature: (cls, condition, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "condition", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager._getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer

- Kind: method
- Signature: (offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "offerToken"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager._packTokenData

- Kind: method
- Signature: (cls, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "token"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.chooseReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.selectable_reward.common.SelectableRewardManager.chooseRewards

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor

- Kind: method
- Signature: (gift, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gift", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.getBonusOptions

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "extractor"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "condition"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor

- Kind: method
- Signature: (gift, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gift"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor

- Kind: method
- Signature: (gift, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gift"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.selectable_reward.common.SelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.selectable_reward.common.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.selectable_reward.common.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.TooltipData", 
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

### gui.selectable_reward.common.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.TooltipData", 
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

### gui.selectable_reward.common.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.TooltipData", 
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

### gui.selectable_reward.common.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

### gui.selectable_reward.common.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

### gui.selectable_reward.common.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

### gui.selectable_reward.common.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

### gui.selectable_reward.common.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.common.TooltipData"
}

### gui.selectable_reward.common.WinbackMultipleOfferProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_WinbackMultipleOfferProcessor__systemMessages", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor"
  ]
}

### gui.selectable_reward.common.WinbackMultipleOfferProcessor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.WinbackMultipleOfferProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/offers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.WinbackSelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MULTIPLE_GIFT_PROCESSOR", 
    "_winbackController", 
    "getBonusOffer", 
    "getFirstOfferGift", 
    "getRawBonusOptions", 
    "isFeatureReward"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### gui.selectable_reward.common.WinbackSelectableRewardManager.getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.WinbackSelectableRewardManager.getFirstOfferGift

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.WinbackSelectableRewardManager.getRawBonusOptions

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.WinbackSelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.common.WinbackSelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/common.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common._logger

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

### gui.selectable_reward.common.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.common.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.selectable_reward.common.BattleMattersOfferProcessor — DECLARES_METHOD → gui.selectable_reward.common.BattleMattersOfferProcessor._successHandler (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersOfferProcessor — INHERITS → gui.shared.gui_items.processors.offers.ReceiveOfferGiftProcessor (Runtime class __bases__)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.BattleMattersSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.BattleMattersSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.BattleMattersSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.selectable_reward.common.BattleMattersSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.BattlePassSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.BattlePassSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.BattlePassSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.EpicSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.EpicSelectableRewardManager.getSelectableBonuses (Runtime class dictionary)
- gui.selectable_reward.common.EpicSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.EpicSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.EpicSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.Features — INHERITS → enum.Enum (Runtime class __bases__)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.fini (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.init (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isActive (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_METHOD → gui.selectable_reward.common.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.selectable_reward.common.IBattleMattersController — DECLARES_PROPERTY → gui.selectable_reward.common.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.selectable_reward.common.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.IItemsCache — DECLARES_METHOD → gui.selectable_reward.common.IItemsCache.fini (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache — DECLARES_METHOD → gui.selectable_reward.common.IItemsCache.init (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache — DECLARES_METHOD → gui.selectable_reward.common.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache — DECLARES_METHOD → gui.selectable_reward.common.IItemsCache.update (Runtime class dictionary)
- gui.selectable_reward.common.IItemsCache — DECLARES_PROPERTY → gui.selectable_reward.common.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.selectable_reward.common.IItemsCache — DECLARES_PROPERTY → gui.selectable_reward.common.IItemsCache.items (Runtime property descriptor)
- gui.selectable_reward.common.IItemsCache — DECLARES_PROPERTY → gui.selectable_reward.common.IItemsCache.waitForSync (Runtime property descriptor)
- gui.selectable_reward.common.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.fini (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.init (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.start (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.stop (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.common.IOffersDataProvider.update (Runtime class dictionary)
- gui.selectable_reward.common.IOffersDataProvider — DECLARES_PROPERTY → gui.selectable_reward.common.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.selectable_reward.common.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.getQuestType (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.isEnabled (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.isFinished (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_METHOD → gui.selectable_reward.common.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.IWinbackController — DECLARES_PROPERTY → gui.selectable_reward.common.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.selectable_reward.common.IWinbackController — DECLARES_PROPERTY → gui.selectable_reward.common.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.selectable_reward.common.IWinbackController — DECLARES_PROPERTY → gui.selectable_reward.common.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.selectable_reward.common.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.selectable_reward.common.OfferEventData — DECLARES_METHOD → gui.selectable_reward.common.OfferEventData.getAllGifts (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData — DECLARES_METHOD → gui.selectable_reward.common.OfferEventData.getFinishTime (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData — DECLARES_METHOD → gui.selectable_reward.common.OfferEventData.getFinishTimeLeft (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData — DECLARES_METHOD → gui.selectable_reward.common.OfferEventData.getFirstGift (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData — DECLARES_METHOD → gui.selectable_reward.common.OfferEventData.getGift (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData — DECLARES_METHOD → gui.selectable_reward.common.OfferEventData.getGiftAvailableCount (Runtime class dictionary)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData._receivedGifts (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData._tokensCache (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.availableGifts (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.availableGiftsCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.availableTokens (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.cdnBannerLogoPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.cdnGiftsBackgroundPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.cdnGiftsTokenImgPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.cdnLocFilePath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.cdnLogoPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.cdnSignBigImgPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.cdnSignSmallImgPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.clicksCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.expiration (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.giftToken (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.giftTokenCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.id (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.isOfferAvailable (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.isOfferUnlocked (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.isOutOfDate (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.isOutOfLimit (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.priority (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.showBanner (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.showInGUI (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.showPrice (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.showWhenZeroCurrency (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — DECLARES_PROPERTY → gui.selectable_reward.common.OfferEventData.token (Runtime property descriptor)
- gui.selectable_reward.common.OfferEventData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.OfferGift — DECLARES_METHOD → gui.selectable_reward.common.OfferGift.limit (Runtime class dictionary)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.bonus (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.bonusType (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.bonuses (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.buttonLabel (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.cdnIconPath (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.cdnImagePath (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.cdnLocFilePath (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.description (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.fromCdn (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.giftCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.highlight (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.icon (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.id (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.inventoryCount (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.isDisabled (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.isVehicle (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.isWithSlotBonus (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.nationFlag (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.price (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.rawBonuses (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.rentType (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.rentValue (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — DECLARES_PROPERTY → gui.selectable_reward.common.OfferGift.title (Runtime property descriptor)
- gui.selectable_reward.common.OfferGift — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.RankedSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.RankedSelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.RankedSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor — DECLARES_METHOD → gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._errorHandler (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor — DECLARES_METHOD → gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._request (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor — DECLARES_METHOD → gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor._successHandler (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveMultipleOfferGiftsProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.selectable_reward.common.ReceiveOfferGiftProcessor._errorHandler (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.selectable_reward.common.ReceiveOfferGiftProcessor._request (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor — DECLARES_METHOD → gui.selectable_reward.common.ReceiveOfferGiftProcessor._successHandler (Runtime class dictionary)
- gui.selectable_reward.common.ReceiveOfferGiftProcessor — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.selectable_reward.common.SelectableBonus — DECLARES_METHOD → gui.selectable_reward.common.SelectableBonus.formatValue (Runtime class dictionary)
- gui.selectable_reward.common.SelectableBonus — DECLARES_METHOD → gui.selectable_reward.common.SelectableBonus.getLightViewModelData (Runtime class dictionary)
- gui.selectable_reward.common.SelectableBonus — DECLARES_METHOD → gui.selectable_reward.common.SelectableBonus.getType (Runtime class dictionary)
- gui.selectable_reward.common.SelectableBonus — DECLARES_METHOD → gui.selectable_reward.common.SelectableBonus.isShowInGUI (Runtime class dictionary)
- gui.selectable_reward.common.SelectableBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager._getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager._packTokenData (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.chooseReward (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.chooseRewards (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.getBonusOptions (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.SelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.selectable_reward.common.SelectableRewardManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common.TooltipData — DECLARES_METHOD → gui.selectable_reward.common.TooltipData._asdict (Runtime class dictionary)
- gui.selectable_reward.common.TooltipData — DECLARES_METHOD → gui.selectable_reward.common.TooltipData._make (Runtime class dictionary)
- gui.selectable_reward.common.TooltipData — DECLARES_METHOD → gui.selectable_reward.common.TooltipData._replace (Runtime class dictionary)
- gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.common.TooltipData.isSpecial (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.common.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.common.TooltipData.specialAlias (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.common.TooltipData.specialArgs (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.common.TooltipData.tooltip (Runtime property descriptor)
- gui.selectable_reward.common.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.selectable_reward.common.WinbackMultipleOfferProcessor — DECLARES_METHOD → gui.selectable_reward.common.WinbackMultipleOfferProcessor._successHandler (Runtime class dictionary)
- gui.selectable_reward.common.WinbackMultipleOfferProcessor — INHERITS → gui.shared.gui_items.processors.offers.ReceiveMultipleOfferGiftsProcessor (Runtime class __bases__)
- gui.selectable_reward.common.WinbackSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.WinbackSelectableRewardManager.getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.WinbackSelectableRewardManager.getFirstOfferGift (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.WinbackSelectableRewardManager.getRawBonusOptions (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager — DECLARES_METHOD → gui.selectable_reward.common.WinbackSelectableRewardManager.isFeatureReward (Runtime class dictionary)
- gui.selectable_reward.common.WinbackSelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- gui.selectable_reward.common.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.selectable_reward.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.selectable_reward.common — IMPORTS → logging (Runtime module namespace reference)
- gui.selectable_reward.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:42Z | runtime_introspection | Read-only REPL inventory: 213 symbols and 212 relationships.
