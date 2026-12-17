# gui.selectable_reward.bonus_packers runtime API

- Module: gui.selectable_reward.bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:42Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.selectable_reward.bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "IOffersDataProvider", 
    "SelectableBonusPacker", 
    "TooltipData", 
    "dependency", 
    "first", 
    "getOfferTokenByGift", 
    "typing"
  ]
}

### gui.selectable_reward.bonus_packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "collectionItemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.IOffersDataProvider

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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider"
}

### gui.selectable_reward.bonus_packers.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.IOffersDataProvider", 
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

### gui.selectable_reward.bonus_packers.SelectableBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SelectableBonusPacker__getBonusOffer", 
    "_SelectableBonusPacker__offersProvider", 
    "_getContentId", 
    "_getToolTip", 
    "_getTooltipSpecialAlias", 
    "_makeRewardItemModel", 
    "_pack", 
    "_packSingleBonus", 
    "getValue"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._getTooltipSpecialAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._makeRewardItemModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.SelectableBonusPacker.getValue

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.SelectableBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/selectable_reward/bonus_packers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.selectable_reward.bonus_packers.TooltipData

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

### gui.selectable_reward.bonus_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData", 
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

### gui.selectable_reward.bonus_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData", 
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

### gui.selectable_reward.bonus_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData", 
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

### gui.selectable_reward.bonus_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

### gui.selectable_reward.bonus_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

### gui.selectable_reward.bonus_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

### gui.selectable_reward.bonus_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

### gui.selectable_reward.bonus_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.selectable_reward.bonus_packers.TooltipData"
}

### gui.selectable_reward.bonus_packers.first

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

### gui.selectable_reward.bonus_packers.getOfferTokenByGift

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 405, 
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

- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.init (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.start (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_METHOD → gui.selectable_reward.bonus_packers.IOffersDataProvider.update (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — DECLARES_PROPERTY → gui.selectable_reward.bonus_packers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker._SelectableBonusPacker__getBonusOffer (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker._getContentId (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker._getToolTip (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker._getTooltipSpecialAlias (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker._makeRewardItemModel (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker._pack (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — DECLARES_METHOD → gui.selectable_reward.bonus_packers.SelectableBonusPacker.getValue (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.SelectableBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_METHOD → gui.selectable_reward.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_METHOD → gui.selectable_reward.bonus_packers.TooltipData._make (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_METHOD → gui.selectable_reward.bonus_packers.TooltipData._replace (Runtime class dictionary)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData — DECLARES_PROPERTY → gui.selectable_reward.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- gui.selectable_reward.bonus_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.selectable_reward.bonus_packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.selectable_reward.bonus_packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:42Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 53 relationships.
