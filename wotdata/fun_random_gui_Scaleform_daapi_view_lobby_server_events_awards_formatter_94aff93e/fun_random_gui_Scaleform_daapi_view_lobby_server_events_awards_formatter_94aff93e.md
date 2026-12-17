# fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters runtime API

- Module: fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:17Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AwardsPacker", 
    "CurtailingAwardsComposer", 
    "FunAssetPacksMixin", 
    "FunCurtailingAwardsComposer", 
    "FunRandomLootBoxFormatter", 
    "FunRandomLootBoxTypes", 
    "FunRandomRewardLootBoxFormatter", 
    "PREMIUM_ENTITLEMENTS", 
    "TokenBonusFormatter", 
    "UniversalPremiumDaysBonusFormatter", 
    "absolute_import", 
    "backport", 
    "formatShortData", 
    "getFunAwardsPacker", 
    "getFunFormatterMap", 
    "getFunSpecialFormatterMap", 
    "getMissionsDefaultFormatterMap", 
    "sortTokenFunc", 
    "viewvalues"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format", 
    "getFormatters"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 562, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mergedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin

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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin", 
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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getShortBonusesData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "preformattedBonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_getIconPath", 
    "_getLootboxIcon", 
    "_getLootboxUserName"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.TokenBonusFormatter", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getIconPath

- Kind: method
- Signature: (self, rarity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rarity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxIcon

- Kind: method
- Signature: (self, lootBox, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lootBox", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxUserName

- Kind: method
- Signature: (self, lootBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lootBox"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getIconPath"
  ], 
  "bases": [
    "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter._getIconPath

- Kind: method
- Signature: (self, rarity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rarity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.PREMIUM_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL_TYPES", 
    "BASIC", 
    "PLUS", 
    "VIP"
  ], 
  "bases": []
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_TokenBonusFormatter__getBRProgressionTooltip", 
    "_TokenBonusFormatter__getBonusFactorImages", 
    "_format", 
    "_formatBRComplexToken", 
    "_formatBonusLabel", 
    "_formatBonusToken", 
    "_formatComplexToken", 
    "_formatExchangeRateToken", 
    "_formatLootBoxToken", 
    "_formatPMToken", 
    "_formatResource", 
    "_getFormattedBonus", 
    "_getLootboxIcon", 
    "_getLootboxUserName", 
    "_getTokenImages", 
    "_getUserName", 
    "eventsCache", 
    "getBonusFactorTooltip", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "complexToken", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1068, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken

- Kind: method
- Signature: (self, complexToken, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "complexToken", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 958, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatPMToken

- Kind: method
- Signature: (self, name, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatResource

- Kind: method
- Signature: (self, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 978, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus

- Kind: method
- Signature: (self, tokenID, token, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tokenID", 
      "token", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon

- Kind: method
- Signature: (self, lootBox, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lootBox", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName

- Kind: method
- Signature: (self, lootBox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lootBox"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getTokenImages

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 898, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_UniversalPremiumDaysBonusFormatter__PREMIUM_DAYS_ICONS", 
    "_format", 
    "_getImages"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._getImages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "hasIcon"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.formatShortData

- Kind: function
- Signature: (bonus, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/awards_formatters.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFunAwardsPacker

- Kind: function
- Signature: (isSpecial=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isSpecial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFunFormatterMap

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
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getFunSpecialFormatterMap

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
    "filename": "fun_random/scripts/client/fun_random/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.getMissionsDefaultFormatterMap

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
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.sortTokenFunc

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

### fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.viewvalues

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

- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker._getBonusFormatter (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker.getFormatters (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.AwardsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.CurtailingAwardsComposer — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunCurtailingAwardsComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getIconPath (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter._getLootboxUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter — INHERITS → gui.server_events.awards_formatters.TokenBonusFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter._getIconPath (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomRewardLootBoxFormatter — INHERITS → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.FunRandomLootBoxFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBRProgressionTooltip (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._TokenBonusFormatter__getBonusFactorImages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBRComplexToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusLabel (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatBonusToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatComplexToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatExchangeRateToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatLootBoxToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatPMToken (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._formatResource (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getFormattedBonus (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxIcon (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getLootboxUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getTokenImages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter._getUserName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter.getBonusFactorTooltip (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.TokenBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._format (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter._getImages (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters.UniversalPremiumDaysBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.server_events.awards_formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:17Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 54 relationships.
