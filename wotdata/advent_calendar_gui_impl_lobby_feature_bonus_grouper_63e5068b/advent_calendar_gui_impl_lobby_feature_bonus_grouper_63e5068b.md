# advent_calendar.gui.impl.lobby.feature.bonus_grouper runtime API

- Module: advent_calendar.gui.impl.lobby.feature.bonus_grouper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:51Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### advent_calendar.gui.impl.lobby.feature.bonus_grouper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AdventCalendarQuestsBonusGrouper", 
    "Booster", 
    "C11nProgressTokenBonus", 
    "DemountKit", 
    "Enum", 
    "GUI_ITEM_TYPE", 
    "IGoodiesCache", 
    "MentoringLicense", 
    "QuestRewardsGroups", 
    "RecertificationForm", 
    "RewardBonusGrouper", 
    "RewardsBonusGroups", 
    "absolute_import", 
    "dependency", 
    "getFlattenedBonuses", 
    "splitBonuses"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_AdventCalendarQuestsBonusGrouper__goodiesCache", 
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCrewSkins", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractTokens", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._emptyExtractor

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewBook

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewSkins

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCurrency

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCustomizations

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractGoodies

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractItems

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractTokens

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper.group

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_Booster__buildPrice", 
    "_Booster__epicController", 
    "_Booster__getActiveBoosterTypes", 
    "_Booster__getActiveBoostersByCategory", 
    "_Booster__getActiveResources", 
    "_Booster__readyForEvent", 
    "_isEnoughMoney", 
    "buyPrices", 
    "category", 
    "getBonusDescription", 
    "getBuyPrice", 
    "getDescription", 
    "getExpiryDate", 
    "getExpiryDateStr", 
    "getIsAttainable", 
    "getQualityIcon", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortLeftTimeStr", 
    "getTypeAsString", 
    "inCooldown", 
    "isAvailable", 
    "isEventBooster", 
    "isHidden", 
    "isReadyToActivate", 
    "isReadyToUpdate", 
    "isReadyToUse", 
    "kpi", 
    "longDescriptionSpecial", 
    "mayPurchase", 
    "quality", 
    "sellPrices", 
    "shortDescriptionSpecial"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BONUS_NAME", 
    "getBranchID", 
    "getProgressLevel", 
    "getStyleID", 
    "getTokenID", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getBranchID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getProgressLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getTokenID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 1658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "bigIcon", 
    "demountKitGuiType", 
    "demountKitType", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getIcon", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitGuiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 988, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BOOSTERS", 
    "CREW_BONUSES_OR_X5", 
    "CURRENCIES_AND_PREMIUM", 
    "CUSTOMIZATIONS", 
    "EXPERIMENTAL_EQUIPMENT_AND_COMPONENTS", 
    "PROGRESSION_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "bigIcon", 
    "description", 
    "formattedShortDescription", 
    "getFormattedValue", 
    "getFullNameForResource", 
    "getOverlayType", 
    "getSellPrice", 
    "icon", 
    "iconInfo", 
    "intCD", 
    "inventoryCount", 
    "isForSale", 
    "itemTypeID", 
    "itemTypeName", 
    "longDescription", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.goodies.goodie_items._Goodie"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.bigIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFormattedValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFullNameForResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1082, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getSellPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 1053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.iconInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.longDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm"
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCurrencies", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractLootBoxes", 
    "_extractProgressionCustomizations", 
    "_extractTman", 
    "_extractTokens", 
    "_goodiesCache", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._emptyExtractor

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCrewBook

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrencies

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrency

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCustomizations

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractGoodies

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractLootBoxes

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractProgressionCustomizations

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTman

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTokens

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper.group

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_BONUS_5X", 
    "COMPONENTS", 
    "CREDITS", 
    "CREW_BONUSES", 
    "CREW_MEMBER", 
    "DECAL", 
    "EXPERIMENTAL_EQUIPMENT", 
    "FREEXP", 
    "LOOTBOX", 
    "MENTORING_LICENSE", 
    "NONE", 
    "PREMIUM", 
    "RECERTIFICATION_FORM", 
    "RESERVE_COMBINED_EXP", 
    "RESERVE_CREDITS", 
    "RESERVE_EXP", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.getFlattenedBonuses

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/advent_helper.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar.gui.impl.lobby.feature.bonus_grouper.splitBonuses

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
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4184, 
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

- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCrewSkins (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper.group (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.AdventCalendarQuestsBonusGrouper — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__buildPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__getActiveResources (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._Booster__readyForEvent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster._isEnoughMoney (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBonusDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getBuyPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDate (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getExpiryDateStr (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getIsAttainable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getQualityIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShopIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getShortLeftTimeStr (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.getTypeAsString (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.mayPurchase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.buyPrices (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.category (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.inCooldown (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isEventBooster (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isHidden (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToActivate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUpdate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.isReadyToUse (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.kpi (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.longDescriptionSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.quality (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.sellPrices (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster.shortDescriptionSpecial (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getBranchID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getProgressLevel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getStyleID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.getTokenID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus.isShowInGUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.C11nProgressTokenBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.formattedShortDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFormattedValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getFullNameForResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getIcon (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getOverlayType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.bigIcon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitGuiType (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.demountKitType (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.description (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.iconInfo (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.intCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.inventoryCount (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.isForSale (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.itemTypeName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.longDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.nationID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.shortDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit.userName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.DemountKit — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum._convert (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.clear (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKit (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDemountKits (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscount (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getDiscounts (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodie (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.formattedShortDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFormattedValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getFullNameForResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getOverlayType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.bigIcon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.description (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.iconInfo (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.intCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.inventoryCount (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.isForSale (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.itemTypeName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.longDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.nationID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.shortDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense.userName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.MentoringLicense — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.QuestRewardsGroups — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.formattedShortDescription (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFormattedValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getFullNameForResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getOverlayType (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.getSellPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.bigIcon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.description (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.iconInfo (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.intCD (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.inventoryCount (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.isForSale (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.itemTypeName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.longDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.nationID (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.shortDescription (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — DECLARES_PROPERTY → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm.userName (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RecertificationForm — INHERITS → gui.goodies.goodie_items._Goodie (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrencies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractLootBoxes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractProgressionCustomizations (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTman (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper.group (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.bonus_grouper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:51Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 143 relationships.
