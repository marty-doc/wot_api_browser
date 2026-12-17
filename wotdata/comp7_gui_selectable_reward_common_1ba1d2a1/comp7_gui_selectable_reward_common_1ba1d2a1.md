# comp7.gui.selectable_reward.common runtime API

- Module: comp7.gui.selectable_reward.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:12Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### comp7.gui.selectable_reward.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7_TOOLTIPS", 
    "Comp7SelectableRewardManager", 
    "Features", 
    "IOffersDataProvider", 
    "SelectableRewardManager", 
    "TooltipData", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "logging", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

### comp7.gui.selectable_reward.common.COMP7_TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_CALENDAR_DAY_INFO", 
    "COMP7_GIFT_TOKEN", 
    "COMP7_LOBBY_SET", 
    "COMP7_ROLE_SKILL_LOBBY_TOOLTIP", 
    "COMP7_SELECTABLE_REWARD", 
    "COMP7_SELECTOR_INFO", 
    "COMP7_SELECTOR_UNAVAILABLE_INFO", 
    "TOURNAMENT_COMP7_BATTLE_RESULTS_RATING_POINTS", 
    "TRAINING_COMP7_BATTLE_RESULTS_RATING_POINTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Kind: method
- Signature: (cls, token, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "token", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCount

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCountPerToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.Comp7SelectableRewardManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "selectableBonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/selectable_reward/common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.gui.selectable_reward.common.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.selectable_reward.common.IOffersDataProvider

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

### comp7.gui.selectable_reward.common.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider"
}

### comp7.gui.selectable_reward.common.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.IOffersDataProvider", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager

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

### comp7.gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus

- Kind: method
- Signature: (cls, condition, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer

- Kind: method
- Signature: (offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager._packTokenData

- Kind: method
- Signature: (cls, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.chooseReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.chooseRewards

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor

- Kind: method
- Signature: (gift, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusOptions

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData

- Kind: method
- Signature: (cls, selectableBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor

- Kind: method
- Signature: (gift, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor

- Kind: method
- Signature: (gift, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.SelectableRewardManager.isFeatureReward

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.SelectableRewardManager", 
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

### comp7.gui.selectable_reward.common.TooltipData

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

### comp7.gui.selectable_reward.common.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData", 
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

### comp7.gui.selectable_reward.common.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData", 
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

### comp7.gui.selectable_reward.common.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData", 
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

### comp7.gui.selectable_reward.common.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

### comp7.gui.selectable_reward.common.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

### comp7.gui.selectable_reward.common.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

### comp7.gui.selectable_reward.common.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

### comp7.gui.selectable_reward.common.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.selectable_reward.common.TooltipData"
}

### comp7.gui.selectable_reward.common._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.selectable_reward.common.first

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

### comp7.gui.selectable_reward.common.viewitems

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

### comp7.gui.selectable_reward.common.viewvalues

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
    "first_line": 296, 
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

- comp7.gui.selectable_reward.common.COMP7_TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.selectable_reward.common.Comp7SelectableRewardManager — INHERITS → gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.selectable_reward.common.Features — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.fini (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getOffer (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.init (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.start (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.stop (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_METHOD → comp7.gui.selectable_reward.common.IOffersDataProvider.update (Runtime class dictionary)
- comp7.gui.selectable_reward.common.IOffersDataProvider — DECLARES_PROPERTY → comp7.gui.selectable_reward.common.IOffersDataProvider.isSynced (Runtime property descriptor)
- comp7.gui.selectable_reward.common.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager._SelectableRewardManager__isAvailableBonus (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOffer (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager._getBonusOfferToken (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager._getFeatureTokens (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager._getGiftTokenFromOffer (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager._iterAvailableTokens (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager._packTokenData (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.chooseReward (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.chooseRewards (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.defaultGiftExtractor (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.getAvailableSelectableBonuses (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusOptions (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.getBonusReceivedOptions (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoices (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.getRemainedChoicesForFeature (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.getSelectableBonuses (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.giftBonusesExtractor (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.giftRawBonusesExtractor (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — DECLARES_METHOD → comp7.gui.selectable_reward.common.SelectableRewardManager.isFeatureReward (Runtime class dictionary)
- comp7.gui.selectable_reward.common.SelectableRewardManager — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_METHOD → comp7.gui.selectable_reward.common.TooltipData._asdict (Runtime class dictionary)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_METHOD → comp7.gui.selectable_reward.common.TooltipData._make (Runtime class dictionary)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_METHOD → comp7.gui.selectable_reward.common.TooltipData._replace (Runtime class dictionary)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → comp7.gui.selectable_reward.common.TooltipData.isSpecial (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → comp7.gui.selectable_reward.common.TooltipData.isWulfTooltip (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → comp7.gui.selectable_reward.common.TooltipData.specialAlias (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → comp7.gui.selectable_reward.common.TooltipData.specialArgs (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData — DECLARES_PROPERTY → comp7.gui.selectable_reward.common.TooltipData.tooltip (Runtime property descriptor)
- comp7.gui.selectable_reward.common.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.gui.selectable_reward.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.selectable_reward.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.selectable_reward.common — IMPORTS → logging (Runtime module namespace reference)
- comp7.gui.selectable_reward.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:12Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 63 relationships.
