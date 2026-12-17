# gui.ranked_battles.ranked_formatters runtime API

- Module: gui.ranked_battles.ranked_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:22Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "AWARDS_ORDER", 
    "AWARDS_SIZES", 
    "CurtailingAwardsComposer", 
    "DEFAULT_REWARDS_COUNT", 
    "YEAR_AWARDS_BONUS_ORDER", 
    "_BonusNameRankedAwardsComposer", 
    "_PERCENT_SYMBOL", 
    "_RankedAwardsComposer", 
    "_UNAVAILABLE_SYMBOL", 
    "_UNAVAILABLE_VALUE", 
    "_getOrderByBonusType", 
    "_getValueOrUnavailable", 
    "_sortBonusesFunc", 
    "backport", 
    "getFloatPercentStrStat", 
    "getFormattedBonusesForYearAwardsWindow", 
    "getIntegerStrStat", 
    "getNonQuestBonuses", 
    "getRankedAwardsFormatter", 
    "getRankedAwardsPacker", 
    "getTimeLongStr", 
    "rankedYearAwardsSortFunction", 
    "text_styles"
  ]
}

### gui.ranked_battles.ranked_formatters.AWARDS_SIZES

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

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer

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

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer", 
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

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer", 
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

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer", 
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

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer", 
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

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer", 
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

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer", 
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

### gui.ranked_battles.ranked_formatters.DEFAULT_REWARDS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packBonus"
  ], 
  "bases": [
    "gui.ranked_battles.ranked_formatters._RankedAwardsComposer"
  ]
}

### gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters._PERCENT_SYMBOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_formatters._RankedAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getFormattedBonuses", 
    "setMaxRewardsCount"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer"
  ]
}

### gui.ranked_battles.ranked_formatters._RankedAwardsComposer.getFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters._RankedAwardsComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonuses", 
      "size", 
      "compareMethod"
    ], 
    "code_flags": 67, 
    "defaults": [
      "small", 
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters._RankedAwardsComposer.setMaxRewardsCount

- Kind: method
- Signature: (self, maxRewardsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters._RankedAwardsComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "maxRewardsCount"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters._UNAVAILABLE_SYMBOL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.ranked_battles.ranked_formatters._UNAVAILABLE_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ranked_battles.ranked_formatters._getOrderByBonusType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusName", 
      "order"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters._getValueOrUnavailable

- Kind: function
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "targetValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters._sortBonusesFunc

- Kind: function
- Signature: (b1, b2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "b1", 
      "b2"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.getFloatPercentStrStat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.getFormattedBonusesForYearAwardsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "rawRewards", 
      "maxRewardsCount", 
      "selectionsLeft"
    ], 
    "code_flags": 67, 
    "defaults": [
      "7", 
      ""
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.getIntegerStrStat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.getRankedAwardsFormatter

- Kind: function
- Signature: (maxRewardsCount=7)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "maxRewardsCount"
    ], 
    "code_flags": 67, 
    "defaults": [
      "7"
    ], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.getRankedAwardsPacker

- Kind: function
- Signature: (context=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/awards_formatters.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.getTimeLongStr

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_formatters.rankedYearAwardsSortFunction

- Kind: function
- Signature: (b1, b2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "b1", 
      "b2"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_formatters.py", 
    "first_line": 69, 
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

- gui.ranked_battles.ranked_formatters.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer._packBonus (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer — INHERITS → gui.ranked_battles.ranked_formatters._RankedAwardsComposer (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters._RankedAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters._RankedAwardsComposer.getFormattedBonuses (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters._RankedAwardsComposer — DECLARES_METHOD → gui.ranked_battles.ranked_formatters._RankedAwardsComposer.setMaxRewardsCount (Runtime class dictionary)
- gui.ranked_battles.ranked_formatters._RankedAwardsComposer — INHERITS → gui.Scaleform.daapi.view.lobby.missions.awards_formatters.CurtailingAwardsComposer (Runtime class __bases__)
- gui.ranked_battles.ranked_formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_formatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:22Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 15 relationships.
