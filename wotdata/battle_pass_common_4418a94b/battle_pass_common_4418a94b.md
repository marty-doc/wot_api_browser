# battle_pass_common runtime API

- Module: battle_pass_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:44Z
- Symbols: 152
- Resources: 0

## Runtime symbols

### battle_pass_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 91, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "BATTLE_PASS_CATEGORY_PATH", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_TOKENS", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_FREE_POSTFIX", 
    "BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_PAID_POSTFIX", 
    "BATTLE_PASS_CONFIG_NAME", 
    "BATTLE_PASS_COST_CURRENCIES", 
    "BATTLE_PASS_ENTITLEMENT_PASS", 
    "BATTLE_PASS_OFFER_TOKEN_PREFIX", 
    "BATTLE_PASS_PDATA_KEY", 
    "BATTLE_PASS_Q_CHAIN_BONUS_NAME", 
    "BATTLE_PASS_Q_CHAIN_TOKEN_PREFIX", 
    "BATTLE_PASS_RANDOM_QUEST_BONUS_NAME", 
    "BATTLE_PASS_RANDOM_QUEST_ID_PREFIX", 
    "BATTLE_PASS_RANDOM_QUEST_TOKEN_PREFIX", 
    "BATTLE_PASS_SELECT_BONUS_NAME", 
    "BATTLE_PASS_SHOP_ENTITLEMENT_PASS", 
    "BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME", 
    "BATTLE_PASS_TICKETS_EVENT", 
    "BATTLE_PASS_TOKEN_3D_STYLE", 
    "BATTLE_PASS_TOKEN_BATTLE_BOOSTER_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_BATTLE_BOOSTER_OFFER", 
    "BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_BLUEPRINT_OFFER", 
    "BATTLE_PASS_TOKEN_BROCHURE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_BROCHURE_OFFER", 
    "BATTLE_PASS_TOKEN_CREW_BOOK_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_CREW_BOOK_OFFER", 
    "BATTLE_PASS_TOKEN_GUIDE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_GUIDE_OFFER", 
    "BATTLE_PASS_TOKEN_LIFETIME", 
    "BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_OFFER", 
    "BATTLE_PASS_TOKEN_NEW_DEVICE_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_NEW_DEVICE_OFFER", 
    "BATTLE_PASS_TOKEN_PASS", 
    "BATTLE_PASS_TOKEN_PREFIX", 
    "BATTLE_PASS_TOKEN_TROPHY_GIFT_OFFER", 
    "BATTLE_PASS_TOKEN_TROPHY_OFFER", 
    "BONUS_MERGERS", 
    "BP_TANKMEN_ENTITLEMENT_TAG_PREFIX", 
    "BattlePassConfig", 
    "BattlePassConsts", 
    "BattlePassRewardReason", 
    "BattlePassState", 
    "BattlePassStatsCommon", 
    "BattlePassTankmenSource", 
    "CurrencyBP", 
    "Enum", 
    "FinalReward", 
    "HOLIDAY_SEASON_OFFSET", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_ERROR", 
    "MASK_TO_REWARD", 
    "MAX_NON_CHAPTER_POINTS", 
    "MAX_POST_PROGRESSION_LEVEL", 
    "MAX_POST_PROGRESSION_POINTS", 
    "MAX_VEHICLE_LEVEL", 
    "NON_CHAPTER_ID", 
    "NON_VEH_CD", 
    "OFFER_TOKEN_PREFIX", 
    "STARTER_PACK_LOGGING_PARTNER_ID", 
    "absolute_import", 
    "bisect", 
    "get3DStyleProgressToken", 
    "getBattlePassByGameMode", 
    "getBattlePassPassEntitlementName", 
    "getBattlePassPassTokenName", 
    "getBattlePassShopEntitlementName", 
    "getLevel", 
    "getMaxAvalable3DStyleProgressInChapter", 
    "getPostProgressionChapterID", 
    "getPostProgressionLevel", 
    "getPostProgressionLevelInCycleForRewards", 
    "getPresentLevel", 
    "getSeasonAndChapterFromBattlePassToken", 
    "getVehicleLevel", 
    "isBattlePassPassToken", 
    "isPostProgressionChapter", 
    "mergeRewards", 
    "namedtuple", 
    "parseIntCompactDescr", 
    "struct", 
    "time", 
    "typing", 
    "unique", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### battle_pass_common.ARENA_BONUS_TYPE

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

### battle_pass_common.BATTLE_PASS_CATEGORY_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_CHOICE_REWARD_OFFER_GIFT_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### battle_pass_common.BATTLE_PASS_CHOICE_REWARD_OFFER_TOKENS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.tuple"
}

### battle_pass_common.BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_FREE_POSTFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_CHOICE_REWARD_OFFER_TOKEN_PAID_POSTFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_ENTITLEMENT_PASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_Q_CHAIN_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_Q_CHAIN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_RANDOM_QUEST_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_RANDOM_QUEST_ID_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_RANDOM_QUEST_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_SELECT_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_SHOP_ENTITLEMENT_PASS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_STYLE_PROGRESS_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TICKETS_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_3D_STYLE

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_BATTLE_BOOSTER_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_BATTLE_BOOSTER_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_BLUEPRINT_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_BLUEPRINT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_BROCHURE_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_BROCHURE_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_CREW_BOOK_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_CREW_BOOK_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_GUIDE_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_GUIDE_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_LIFETIME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### battle_pass_common.BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_MODERNIZED_DEVICE_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_NEW_DEVICE_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_NEW_DEVICE_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_PASS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_TROPHY_GIFT_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BATTLE_PASS_TOKEN_TROPHY_OFFER

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.BP_TANKMEN_ENTITLEMENT_TAG_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battle_pass_common.BattlePassConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "REWARD_IDX", 
    "TAGS_IDX", 
    "bonusPointsList", 
    "capBonus", 
    "capBonusForVehTypeCompDescr", 
    "capBonusList", 
    "chapters", 
    "currentCollectionId", 
    "finalOfferTime", 
    "getAllRegularChaptersStarterPack", 
    "getAvailableStyles", 
    "getBattlePassCost", 
    "getChapter", 
    "getChapterBorders", 
    "getChapterExpireTimestamp", 
    "getChapterIDs", 
    "getChapterLevels", 
    "getChapterRewards", 
    "getChapterStarterPack", 
    "getChapterStyleID", 
    "getExtraChapterIds", 
    "getFreeReward", 
    "getMainChapterIds", 
    "getMaxChapterLevel", 
    "getMaxChapterPoints", 
    "getPaidReward", 
    "getRegularChapterIds", 
    "getRewardByMask", 
    "getRewardByType", 
    "getRewardTypes", 
    "getSeasonRewards", 
    "getSpecialVehicles", 
    "getSpecialVehiclesByGameMode", 
    "getTags", 
    "getTankmenScreens", 
    "isActive", 
    "isBuyingAllowed", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionPresent", 
    "isRegularChapter", 
    "isSeasonTimeOver", 
    "isSpecialVehicle", 
    "iterRewardRanges", 
    "mode", 
    "points", 
    "postProgressionChapterID", 
    "postProgressionCycleLength", 
    "seasonFinish", 
    "seasonID", 
    "seasonNum", 
    "seasonStart", 
    "vehCDCaps", 
    "vehLevelCaps", 
    "vehicleCapacity", 
    "vehicleContribution"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_pass_common.BattlePassConfig.bonusPointsList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "isWinner", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      "1"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.capBonus

- Kind: method
- Signature: (self, vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.capBonusForVehTypeCompDescr

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.capBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.chapters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.currentCollectionId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.finalOfferTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.getAllRegularChaptersStarterPack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getAvailableStyles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapterBorders

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapterExpireTimestamp

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapterLevels

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapterRewards

- Kind: method
- Signature: (self, chapterID, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getChapterStyleID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getExtraChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getFreeReward

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getMainChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getMaxChapterLevel

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getMaxChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getPaidReward

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getRegularChapterIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getRewardByMask

- Kind: method
- Signature: (self, chapterID, level, rewardMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getRewardByType

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getSeasonRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getSpecialVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getSpecialVehiclesByGameMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getTags

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isActive

- Kind: method
- Signature: (self, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isBuyingAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isGameModeEnabled

- Kind: method
- Signature: (self, gameMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isHoliday

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isPostProgressionPresent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.isRegularChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isSeasonTimeOver

- Kind: method
- Signature: (self, curTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.isSpecialVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.iterRewardRanges

- Kind: method
- Signature: (prevLvl, newLvl, rewardMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "prevLvl", 
      "newLvl", 
      "rewardMask"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.postProgressionChapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.postProgressionCycleLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.seasonFinish

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.seasonID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.seasonNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.seasonStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.vehCDCaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.vehLevelCaps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_pass_common.BattlePassConfig"
}

### battle_pass_common.BattlePassConfig.vehicleCapacity

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConfig.vehicleContribution

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_pass_common.BattlePassRewardReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE", 
    "DEFAULT", 
    "INVOICE", 
    "PURCHASE_BATTLE_PASS", 
    "PURCHASE_BATTLE_PASS_LEVELS", 
    "PURCHASE_BATTLE_PASS_MULTIPLE", 
    "PURCHASE_BATTLE_PASS_WITH_LEVELS", 
    "PURCHASE_REASONS", 
    "REASONS_WITH_STARTER_PACK", 
    "SELECT_CHAPTER", 
    "SELECT_REWARD", 
    "STYLE_UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_pass_common.BattlePassState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "COMPLETED", 
    "PAUSED", 
    "POST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_pass_common.BattlePassStatsCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "OtherStats", 
    "SeasonStats", 
    "_CNT_SEASONS_FORMAT", 
    "_OTHER_STATS_FORMAT", 
    "_SEASON_ID_FORMAT", 
    "_packList", 
    "_unpackList", 
    "getEmptyPackedSeasonStats", 
    "initialChapterData", 
    "initialSeasonStatsData", 
    "makeSeasonStats", 
    "packSeasonStats", 
    "packSeasonStatsWithPrevStats", 
    "unpackAllSeasonStats", 
    "unpackSeasonStats"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_pass_common.BattlePassStatsCommon._packList

- Kind: method
- Signature: (inputList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "inputList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon._unpackList

- Kind: method
- Signature: (packed, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "packed", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.getEmptyPackedSeasonStats

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.initialChapterData

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.initialSeasonStatsData

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.makeSeasonStats

- Kind: method
- Signature: (seasonID, vehiclePoints, seasonStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "seasonID", 
      "vehiclePoints", 
      "seasonStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.packSeasonStats

- Kind: method
- Signature: (seasonStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.packSeasonStatsWithPrevStats

- Kind: method
- Signature: (prevPackedStats, seasonStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "prevPackedStats", 
      "seasonStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.unpackAllSeasonStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "packedStats", 
      "curOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassStatsCommon.unpackSeasonStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.BattlePassStatsCommon", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "packed", 
      "offset"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.BattlePassTankmenSource

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "PROGRESSION", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_pass_common.CurrencyBP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIT", 
    "TALER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_pass_common.Enum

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

### battle_pass_common.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_pass_common.Enum", 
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

### battle_pass_common.FinalReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ATTACHMENTS_SET", 
    "BATTLE_QUEST", 
    "PROGRESSIVE_STYLE", 
    "STYLE", 
    "TANKMAN", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### battle_pass_common.HOLIDAY_SEASON_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81991, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### battle_pass_common.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_pass_common.MAX_NON_CHAPTER_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.MAX_POST_PROGRESSION_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.MAX_POST_PROGRESSION_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.NON_CHAPTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.NON_VEH_CD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### battle_pass_common.STARTER_PACK_LOGGING_PARTNER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_pass_common.get3DStyleProgressToken

- Kind: function
- Signature: (seasonID, chapter, progressLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "seasonID", 
      "chapter", 
      "progressLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getBattlePassByGameMode

- Kind: function
- Signature: (arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_integration.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getBattlePassPassEntitlementName

- Kind: function
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getBattlePassPassTokenName

- Kind: function
- Signature: (season, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "season", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getBattlePassShopEntitlementName

- Kind: function
- Signature: (season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "curPoints", 
      "levelPoints", 
      "prevLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getMaxAvalable3DStyleProgressInChapter

- Kind: function
- Signature: (seasonID, chapter, tokensIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "seasonID", 
      "chapter", 
      "tokensIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getPostProgressionChapterID

- Kind: function
- Signature: (seasonNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seasonNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getPostProgressionLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "curPoints", 
      "cyclePoints", 
      "prevLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getPostProgressionLevelInCycleForRewards

- Kind: function
- Signature: (cycleLength, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cycleLength", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getPresentLevel

- Kind: function
- Signature: (rawLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getSeasonAndChapterFromBattlePassToken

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
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.getVehicleLevel

- Kind: function
- Signature: (vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.isBattlePassPassToken

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.mergeRewards

- Kind: function
- Signature: (storage, rewardsToMerge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "storage", 
      "rewardsToMerge"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.namedtuple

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

### battle_pass_common.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_pass_common.viewitems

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

### battle_pass_common.viewvalues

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

### battle_pass_common.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.bonusPointsList (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.capBonus (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.capBonusForVehTypeCompDescr (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.capBonusList (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getAllRegularChaptersStarterPack (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getAvailableStyles (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getBattlePassCost (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapter (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapterBorders (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapterExpireTimestamp (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapterIDs (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapterLevels (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapterRewards (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapterStarterPack (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getChapterStyleID (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getExtraChapterIds (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getFreeReward (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getMainChapterIds (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getMaxChapterLevel (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getMaxChapterPoints (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getPaidReward (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getRegularChapterIds (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getRewardByMask (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getRewardByType (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getRewardTypes (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getSeasonRewards (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getSpecialVehicles (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getSpecialVehiclesByGameMode (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getTags (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.getTankmenScreens (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isActive (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isBuyingAllowed (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isDisabled (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isEnabled (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isExtraChapter (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isGameModeEnabled (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isPaused (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isRegularChapter (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isSeasonTimeOver (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.isSpecialVehicle (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.iterRewardRanges (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.vehicleCapacity (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_METHOD → battle_pass_common.BattlePassConfig.vehicleContribution (Runtime class dictionary)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.chapters (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.currentCollectionId (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.finalOfferTime (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.isHoliday (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.isPostProgressionPresent (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.mode (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.points (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.postProgressionChapterID (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.postProgressionCycleLength (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.seasonFinish (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.seasonID (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.seasonNum (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.seasonStart (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.vehCDCaps (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — DECLARES_PROPERTY → battle_pass_common.BattlePassConfig.vehLevelCaps (Runtime property descriptor)
- battle_pass_common.BattlePassConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassRewardReason — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassState — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon._packList (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon._unpackList (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.getEmptyPackedSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.initialChapterData (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.initialSeasonStatsData (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.makeSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.packSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.packSeasonStatsWithPrevStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.unpackAllSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — DECLARES_METHOD → battle_pass_common.BattlePassStatsCommon.unpackSeasonStats (Runtime class dictionary)
- battle_pass_common.BattlePassStatsCommon — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common.BattlePassTankmenSource — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common.CurrencyBP — INHERITS → enum.Enum (Runtime class __bases__)
- battle_pass_common.Enum — DECLARES_METHOD → battle_pass_common.Enum._convert (Runtime class dictionary)
- battle_pass_common.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common.FinalReward — INHERITS → __builtin__.str (Runtime class __bases__)
- battle_pass_common.FinalReward — INHERITS → enum.Enum (Runtime class __bases__)
- battle_pass_common.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_pass_common — IMPORTS → bisect (Runtime module namespace reference)
- battle_pass_common — IMPORTS → items.vehicles (Runtime module namespace reference)
- battle_pass_common — IMPORTS → struct (Runtime module namespace reference)
- battle_pass_common — IMPORTS → time (Runtime module namespace reference)
- battle_pass_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:44Z | runtime_introspection | Read-only REPL inventory: 152 symbols and 85 relationships.
