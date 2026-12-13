# gui.impl.lobby.battle_results.missions_progress.rewards_helper runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.rewards_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:54:20Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.rewards_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "TokensBonus", 
    "_RANDOM_REWARD_PLACEHOLDER_SUFFIX", 
    "_isRandomRewardPlaceholder", 
    "convertTokensInBonusData", 
    "getBonusDataFromOneOfBonuses", 
    "packBonusesWithActualTokensConvertion", 
    "packBonusesWithTokensConvertionIfCompleted", 
    "packQuestBonusModelAndTooltipData"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus"
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper._RANDOM_REWARD_PLACEHOLDER_SUFFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper._isRandomRewardPlaceholder

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.convertTokensInBonusData

- Kind: function
- Signature: (event, bonusData, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.getBonusDataFromOneOfBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.packBonusesWithActualTokensConvertion

- Kind: function
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.packBonusesWithTokensConvertionIfCompleted

- Kind: function
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker, complete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.rewards_helper.packQuestBonusModelAndTooltipData

- Kind: function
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

- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.formatValue (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.getTokens (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus.isShowInGUI (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.rewards_helper.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:20Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 5 relationships.
