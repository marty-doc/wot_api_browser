# gui.ranked_battles.ranked_formatters runtime API

- Module: gui.ranked_battles.ranked_formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:09Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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
  "attribute_count": 5, 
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
  "attribute_count": 9, 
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
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
}

### gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters.CurtailingAwardsComposer"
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
  "attribute_count": 3, 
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
  "owner_class": "gui.ranked_battles.ranked_formatters._BonusNameRankedAwardsComposer"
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
  "attribute_count": 5, 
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
  "owner_class": "gui.ranked_battles.ranked_formatters._RankedAwardsComposer"
}

### gui.ranked_battles.ranked_formatters._RankedAwardsComposer.setMaxRewardsCount

- Kind: method
- Signature: (self, maxRewardsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ranked_battles.ranked_formatters._RankedAwardsComposer"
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
  "callable": true
}

### gui.ranked_battles.ranked_formatters._getValueOrUnavailable

- Kind: function
- Signature: (targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters._sortBonusesFunc

- Kind: function
- Signature: (b1, b2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.getFloatPercentStrStat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.getFormattedBonusesForYearAwardsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.getIntegerStrStat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.getRankedAwardsFormatter

- Kind: function
- Signature: (maxRewardsCount=7)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.getRankedAwardsPacker

- Kind: function
- Signature: (context=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.getTimeLongStr

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.ranked_battles.ranked_formatters.rankedYearAwardsSortFunction

- Kind: function
- Signature: (b1, b2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:26:09Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 15 relationships.
