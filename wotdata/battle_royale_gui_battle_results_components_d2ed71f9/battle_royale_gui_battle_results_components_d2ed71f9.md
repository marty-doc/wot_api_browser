# battle_royale.gui.battle_results.components runtime API

- Module: battle_royale.gui.battle_results.components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:06Z
- Symbols: 301
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_results.components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ArenaBonusTypeNameBlock", 
    "BattlePassBlock", 
    "BattleRoyaleArenaNameBlock", 
    "BattleRoyaleDailyBonusFactorBlock", 
    "BattleRoyaleFinancialBlock", 
    "BattleRoyaleFinancialPremBlock", 
    "BattleRoyaleIsPremiumBlock", 
    "BattleRoyaleIsSquadModeBlock", 
    "BattleRoyalePersonalVehicleBlock", 
    "BattleRoyalePlayerBlock", 
    "BattleRoyalePlayerPlaceBlock", 
    "BattleRoyaleRewardsBlock", 
    "BattleRoyaleStatsBlock", 
    "BattleRoyaleStatsItemBlock", 
    "BattleRoyaleTeamStatsBlock", 
    "BattleRoyaleVehicleStatusBlock", 
    "BattleRoyaleVehiclesBlock", 
    "Currency", 
    "DEATH_REASON_ALIVE", 
    "IBattleRoyaleController", 
    "IBattleSessionProvider", 
    "IEventsCache", 
    "IItemsCache", 
    "KilledBySquadParameter", 
    "PersonalPlayerNameBlock", 
    "PersonalVehiclesBlock", 
    "PlaceParameter", 
    "R", 
    "SOLO_ITEMS_ORDER", 
    "SQUAD_ITEMS_ORDER", 
    "SimpleEfficiencyParameter", 
    "StatsItemType", 
    "ValueReplay", 
    "ValueReplayConnector", 
    "WinStatus", 
    "_BRCoinReplayRecords", 
    "_STPCoinReplayRecords", 
    "_THE_BEST_RANK", 
    "_isSquadMode", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "base", 
    "battleResultsConfig", 
    "defaultdict", 
    "dependency", 
    "isBattleRoyale", 
    "isQuestCompleted", 
    "lfilter", 
    "logging", 
    "long", 
    "records", 
    "replaceHyphenToUnderscore", 
    "sort_keys", 
    "viewitems"
  ]
}

### battle_royale.gui.battle_results.components.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattlePassBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "bpTopPoints", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattlePassBlock.bpTopPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattlePassBlock"
}

### battle_royale.gui.battle_results.components.BattlePassBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattlePassBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "dailyBonusFactor", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.dailyBonusFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_BattleRoyaleFinancialBlock__eventsCache", 
    "_BattleRoyaleFinancialBlock__getCoinsQuestBonus", 
    "_getBrCoins", 
    "_getStpCoins", 
    "brcoin", 
    "credits", 
    "crystal", 
    "setRecord", 
    "stpcoin", 
    "xp"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._BattleRoyaleFinancialBlock__getCoinsQuestBonus

- Kind: method
- Signature: (self, questProgress, currencyCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questProgress", 
      "currencyCode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getBrCoins

- Kind: method
- Signature: (self, result, reusable, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "result", 
      "reusable", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getStpCoins

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.brcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.stpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "credits", 
    "setRecord", 
    "xp"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isObserver", 
    "setRecord", 
    "setVehicle", 
    "vehicleName", 
    "vehicleType"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setVehicle

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "achievedLevel", 
    "clanAbbrev", 
    "damage", 
    "databaseID", 
    "hiddenName", 
    "isPersonal", 
    "isPersonalSquad", 
    "kills", 
    "place", 
    "prebattleID", 
    "setRecord", 
    "squadIdx", 
    "userName", 
    "vehicleName", 
    "vehicleType"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.achievedLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.databaseID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.hiddenName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonalSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.place

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.prebattleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.squadIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BattleRoyalePlayerPlaceBlock__sessionProvider", 
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BattleRoyaleRewardsBlock__QUESTS_WITH_MEDALS", 
    "_BattleRoyaleRewardsBlock__battleRoyaleController", 
    "_BattleRoyaleRewardsBlock__eventsCache", 
    "_BattleRoyaleRewardsBlock__getAchievementQuestsCondition", 
    "_BattleRoyaleRewardsBlock__getAchievements", 
    "_BattleRoyaleRewardsBlock__getBonuses", 
    "_BattleRoyaleRewardsBlock__getBrAwardTokens", 
    "_BattleRoyaleRewardsBlock__getCompletedQuests", 
    "_BattleRoyaleRewardsBlock__getDailyQuestsCondition", 
    "achievements", 
    "bonuses", 
    "brAwardTokens", 
    "completedQuests", 
    "completedQuestsCount", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievementQuestsCondition

- Kind: method
- Signature: (self, qID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "qID", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievements

- Kind: method
- Signature: (self, questProgress, allQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questProgress", 
      "allQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBonuses

- Kind: method
- Signature: (allQuests, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "allQuests", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBrAwardTokens

- Kind: method
- Signature: (result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getCompletedQuests

- Kind: method
- Signature: (questProgress, condition, allQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "questProgress", 
      "condition", 
      "allQuests"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getDailyQuestsCondition

- Kind: method
- Signature: (self, qID, allQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "qID", 
      "allQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.achievements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.brAwardTokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_itemsFactory", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_DEFAULT_ICON", 
    "_ICON_PATH", 
    "_getMaxValue", 
    "_getValue", 
    "_getWreathImage", 
    "_isTop", 
    "maxValue", 
    "setRecord", 
    "type", 
    "value", 
    "wreathImage"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getMaxValue

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getValue

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getWreathImage

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._isTop

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.maxValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.wreathImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleRoyaleVehicleStatusBlock__itemsCache", 
    "isSelfDestroyer", 
    "killer", 
    "setRecord", 
    "vehicleState"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.isSelfDestroyer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.killer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock"
}

### battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createComponent"
  ], 
  "bases": [
    "gui.battle_results.components.personal.PersonalVehiclesBlock"
  ]
}

### battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock._createComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.battle_results.components.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.battle_results.components.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController"
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider"
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_results.components.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

### battle_royale.gui.battle_results.components.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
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
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

### battle_royale.gui.battle_results.components.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

### battle_royale.gui.battle_results.components.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

### battle_royale.gui.battle_results.components.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IEventsCache"
}

### battle_royale.gui.battle_results.components.IItemsCache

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

### battle_royale.gui.battle_results.components.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

### battle_royale.gui.battle_results.components.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache", 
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

### battle_royale.gui.battle_results.components.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache", 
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

### battle_royale.gui.battle_results.components.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

### battle_royale.gui.battle_results.components.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache", 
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

### battle_royale.gui.battle_results.components.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache", 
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

### battle_royale.gui.battle_results.components.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.IItemsCache"
}

### battle_royale.gui.battle_results.components.KilledBySquadParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getValue", 
    "_isTop"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
  ]
}

### battle_royale.gui.battle_results.components.KilledBySquadParameter._getValue

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.KilledBySquadParameter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.KilledBySquadParameter._isTop

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.KilledBySquadParameter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "clanAbbrev", 
    "setRecord", 
    "userName"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.clanAbbrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.PersonalPlayerNameBlock"
}

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.PersonalPlayerNameBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.battle_results.components.PersonalPlayerNameBlock"
}

### battle_royale.gui.battle_results.components.PersonalVehiclesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_createComponent", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### battle_royale.gui.battle_results.components.PersonalVehiclesBlock._createComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.PersonalVehiclesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/personal.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.PersonalVehiclesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.PersonalVehiclesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/personal.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.PlaceParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMaxValue", 
    "_getValue", 
    "_getWreathImage"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
  ]
}

### battle_royale.gui.battle_results.components.PlaceParameter._getMaxValue

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.PlaceParameter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.PlaceParameter._getValue

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.PlaceParameter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.PlaceParameter._getWreathImage

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.PlaceParameter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.SimpleEfficiencyParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getValue", 
    "_isTop"
  ], 
  "bases": [
    "battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock"
  ]
}

### battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._getValue

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.SimpleEfficiencyParameter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._isTop

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.SimpleEfficiencyParameter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.StatsItemType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DAMAGE_BLOCK", 
    "DAMAGE_DEAL", 
    "KILLS_SOLO", 
    "KILLS_SQUAD", 
    "PLACE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_results.components.ValueReplay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "ADD", 
    "ADDCOEFF", 
    "DIV", 
    "FACTOR", 
    "LAST", 
    "MUL", 
    "SET", 
    "SUB", 
    "SUBCOEFF", 
    "TAG", 
    "_ValueReplay__OPERATORS", 
    "_ValueReplay__addCoeffImpl", 
    "_ValueReplay__checkParam", 
    "_ValueReplay__getFactorValue", 
    "_ValueReplay__opAdd", 
    "_ValueReplay__opAddCoeff", 
    "_ValueReplay__opFactor", 
    "_ValueReplay__opMul", 
    "_ValueReplay__opSet", 
    "_ValueReplay__opSub", 
    "_ValueReplay__opSubCoeff", 
    "_ValueReplay__opTag", 
    "_ValueReplay__setInitial", 
    "_ValueReplay__validate", 
    "addMultipliedValue", 
    "applyFactorToTag", 
    "getDiffForTag", 
    "makeStepCompDescr", 
    "pack", 
    "parseStepCompDescr", 
    "recordName", 
    "subMultipliedValue", 
    "tag", 
    "unpack"
  ], 
  "bases": []
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__addCoeffImpl

- Kind: method
- Signature: (self, initial, value, coeff, op)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initial", 
      "value", 
      "coeff", 
      "op"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__checkParam

- Kind: method
- Signature: (self, param)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "param"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__getFactorValue

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAdd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAddCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "coeff", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opMul

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSet

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "_1"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSub

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "_", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSubCoeff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "other", 
      "coeff", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_1", 
      "_2", 
      "x"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__setInitial

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "param1", 
      "param2", 
      "initial"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.addMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "coeff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.applyFactorToTag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.getDiffForTag

- Kind: method
- Signature: (self, seekForTagName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seekForTagName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.makeStepCompDescr

- Kind: method
- Signature: (op, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "op", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.parseStepCompDescr

- Kind: method
- Signature: (packedStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedStep"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.recordName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay"
}

### battle_royale.gui.battle_results.components.ValueReplay.subMultipliedValue

- Kind: method
- Signature: (self, other, coeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "other", 
      "coeff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.tag

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplay.unpack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplayConnector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ValueReplayConnector__getSecondValueByIndex", 
    "_ValueReplayConnector__getSecondValueByName", 
    "_ValueReplayConnector__splitName", 
    "_battleResults", 
    "_battleResultsStruct", 
    "_bitCoder", 
    "index", 
    "indexToNames", 
    "makeIndex", 
    "parseIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex

- Kind: method
- Signature: (self, cont, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cont", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByName

- Kind: method
- Signature: (self, cont, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cont", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__splitName

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplayConnector.index

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "item2"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplayConnector.indexToNames

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplayConnector.makeIndex

- Kind: method
- Signature: (paramIndex, paramSubIndex, secondParamIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "paramIndex", 
      "paramSubIndex", 
      "secondParamIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.ValueReplayConnector.parseIndex

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.ValueReplayConnector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ValueReplay.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.WinStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DRAW", 
    "LOSE", 
    "WIN", 
    "empty", 
    "fromWinnerTeam", 
    "getStatus", 
    "isDraw", 
    "isLose", 
    "isValid", 
    "isWin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_results.components.WinStatus.empty

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.WinStatus.fromWinnerTeam

- Kind: method
- Signature: (cls, winnerTeam, isAlly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "winnerTeam", 
      "isAlly"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.WinStatus.getStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.WinStatus.isDraw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.WinStatus.isLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.WinStatus.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.WinStatus.isWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.components.WinStatus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_constants.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components._BRCoinReplayRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

### battle_royale.gui.battle_results.components._STPCoinReplayRecords

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.reusable.records.ReplayRecords"
  ]
}

### battle_royale.gui.battle_results.components._THE_BEST_RANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.battle_results.components._isSquadMode

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "reusable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_results/components.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components._logger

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

### battle_royale.gui.battle_results.components.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### battle_royale.gui.battle_results.components.isBattleRoyale

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.isQuestCompleted

- Kind: function
- Signature: (_, pPrev, pCur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "pPrev", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/progress/progress_helpers.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### battle_royale.gui.battle_results.components.long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_results.components.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_results.components.viewitems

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

- battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ArenaBonusTypeNameBlock — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattlePassBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattlePassBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattlePassBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattlePassBlock.bpTopPoints (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattlePassBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleArenaNameBlock — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock.dailyBonusFactor (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleDailyBonusFactorBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._BattleRoyaleFinancialBlock__getCoinsQuestBonus (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getBrCoins (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock._getStpCoins (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.brcoin (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.credits (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.crystal (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.stpcoin (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock.xp (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.credits (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock.xp (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleFinancialPremBlock — INHERITS → battle_royale.gui.battle_results.components.BattleRoyaleFinancialBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleIsPremiumBlock — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleIsSquadModeBlock — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.setVehicle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.isObserver (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock.vehicleType (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePersonalVehicleBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.achievedLevel (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.clanAbbrev (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.damage (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.databaseID (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.hiddenName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonal (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.isPersonalSquad (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.kills (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.place (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.prebattleID (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.squadIdx (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.userName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock.vehicleType (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock._convert (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyalePlayerPlaceBlock — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievementQuestsCondition (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getAchievements (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBonuses (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getBrAwardTokens (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getCompletedQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock._BattleRoyaleRewardsBlock__getDailyQuestsCondition (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.achievements (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.bonuses (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.brAwardTokens (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuests (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock.completedQuestsCount (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleRewardsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getMaxValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._getWreathImage (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock._isTop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.maxValue (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.type (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.value (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock.wreathImage (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleTeamStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.isSelfDestroyer (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.killer (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock.vehicleState (Runtime property descriptor)
- battle_royale.gui.battle_results.components.BattleRoyaleVehicleStatusBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock._createComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.BattleRoyaleVehiclesBlock — INHERITS → gui.battle_results.components.personal.PersonalVehiclesBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.Currency — DECLARES_METHOD → battle_royale.gui.battle_results.components.Currency.convertExternal (Runtime class dictionary)
- battle_royale.gui.battle_results.components.Currency — DECLARES_METHOD → battle_royale.gui.battle_results.components.Currency.currencyExternalName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.Currency — DECLARES_METHOD → battle_royale.gui.battle_results.components.Currency.currencyInternalName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.exit (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.getCtx (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.start (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.stop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_METHOD → battle_royale.gui.battle_results.components.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IBattleSessionProvider.battleCache (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IBattleSessionProvider.dynamic (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IBattleSessionProvider.invitations (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IBattleSessionProvider.shared (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.IItemsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IItemsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IItemsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IItemsCache — DECLARES_METHOD → battle_royale.gui.battle_results.components.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.battle_results.components.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.battle_results.components.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.battle_results.components.KilledBySquadParameter — DECLARES_METHOD → battle_royale.gui.battle_results.components.KilledBySquadParameter._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.KilledBySquadParameter — DECLARES_METHOD → battle_royale.gui.battle_results.components.KilledBySquadParameter._isTop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.KilledBySquadParameter — INHERITS → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.clanAbbrev (Runtime property descriptor)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.PersonalPlayerNameBlock.userName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.PersonalPlayerNameBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.PersonalVehiclesBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.PersonalVehiclesBlock._createComponent (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PersonalVehiclesBlock — DECLARES_METHOD → battle_royale.gui.battle_results.components.PersonalVehiclesBlock.setRecord (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PersonalVehiclesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.PlaceParameter — DECLARES_METHOD → battle_royale.gui.battle_results.components.PlaceParameter._getMaxValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PlaceParameter — DECLARES_METHOD → battle_royale.gui.battle_results.components.PlaceParameter._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PlaceParameter — DECLARES_METHOD → battle_royale.gui.battle_results.components.PlaceParameter._getWreathImage (Runtime class dictionary)
- battle_royale.gui.battle_results.components.PlaceParameter — INHERITS → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.SimpleEfficiencyParameter — DECLARES_METHOD → battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._getValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.SimpleEfficiencyParameter — DECLARES_METHOD → battle_royale.gui.battle_results.components.SimpleEfficiencyParameter._isTop (Runtime class dictionary)
- battle_royale.gui.battle_results.components.SimpleEfficiencyParameter — INHERITS → battle_royale.gui.battle_results.components.BattleRoyaleStatsItemBlock (Runtime class __bases__)
- battle_royale.gui.battle_results.components.StatsItemType — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.ValueReplayConnector — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByIndex (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__getSecondValueByName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplayConnector._ValueReplayConnector__splitName (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplayConnector.index (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplayConnector.indexToNames (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplayConnector.makeIndex (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplayConnector.parseIndex (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplayConnector — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__addCoeffImpl (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__checkParam (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__getFactorValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAdd (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opAddCoeff (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opFactor (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opMul (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSet (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSub (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opSubCoeff (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__opTag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__setInitial (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay._ValueReplay__validate (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.addMultipliedValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.applyFactorToTag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.getDiffForTag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.makeStepCompDescr (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.pack (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.parseStepCompDescr (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.subMultipliedValue (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.tag (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_METHOD → battle_royale.gui.battle_results.components.ValueReplay.unpack (Runtime class dictionary)
- battle_royale.gui.battle_results.components.ValueReplay — DECLARES_PROPERTY → battle_royale.gui.battle_results.components.ValueReplay.recordName (Runtime property descriptor)
- battle_royale.gui.battle_results.components.WinStatus — DECLARES_METHOD → battle_royale.gui.battle_results.components.WinStatus.empty (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus — DECLARES_METHOD → battle_royale.gui.battle_results.components.WinStatus.fromWinnerTeam (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus — DECLARES_METHOD → battle_royale.gui.battle_results.components.WinStatus.getStatus (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus — DECLARES_METHOD → battle_royale.gui.battle_results.components.WinStatus.isDraw (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus — DECLARES_METHOD → battle_royale.gui.battle_results.components.WinStatus.isLose (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus — DECLARES_METHOD → battle_royale.gui.battle_results.components.WinStatus.isValid (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus — DECLARES_METHOD → battle_royale.gui.battle_results.components.WinStatus.isWin (Runtime class dictionary)
- battle_royale.gui.battle_results.components.WinStatus — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components._BRCoinReplayRecords — INHERITS → gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- battle_royale.gui.battle_results.components._STPCoinReplayRecords — INHERITS → gui.battle_results.reusable.records.ReplayRecords (Runtime class __bases__)
- battle_royale.gui.battle_results.components.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- battle_royale.gui.battle_results.components.long — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.components — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.battle_results.components — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- battle_royale.gui.battle_results.components — IMPORTS → gui.battle_results.reusable.records (Runtime module namespace reference)
- battle_royale.gui.battle_results.components — IMPORTS → gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- battle_royale.gui.battle_results.components — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.battle_results.components — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.battle_results.components — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:06Z | runtime_introspection | Read-only REPL inventory: 301 symbols and 297 relationships.
