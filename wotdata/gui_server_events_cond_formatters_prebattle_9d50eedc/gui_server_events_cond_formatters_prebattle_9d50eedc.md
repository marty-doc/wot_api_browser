# gui.server_events.cond_formatters.prebattle runtime API

- Module: gui.server_events.cond_formatters.prebattle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:51Z
- Symbols: 153
- Resources: 0

## Runtime symbols

### gui.server_events.cond_formatters.prebattle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ArenaType", 
    "CAMOUFLAGE_KINDS", 
    "CONDITION_ICON", 
    "ConditionFormatter", 
    "ICON_SIZE", 
    "MissionsBattleConditionsFormatter", 
    "MissionsPreBattleConditionsFormatter", 
    "QUESTS", 
    "RES_ICONS", 
    "SimpleMissionsFormatter", 
    "SoftException", 
    "VERTICAL_SPACE", 
    "_BattleBonusTypeFormatter", 
    "_BattleCamouflageFormatter", 
    "_BattleClanMembershipFormatter", 
    "_BattleMapFormatter", 
    "_BattleSquadFormatter", 
    "_CorrespondedCamouflageFormatter", 
    "_InstalledItemsConditionFormatter", 
    "_InstalledModulesGroupFormatter", 
    "findFirst", 
    "formatters", 
    "i18n", 
    "icons", 
    "makeTooltip", 
    "packDescriptionField", 
    "packSimpleTitle", 
    "text_styles"
  ]
}

### gui.server_events.cond_formatters.prebattle.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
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

### gui.server_events.cond_formatters.prebattle.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

### gui.server_events.cond_formatters.prebattle.ConditionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_format", 
    "_getSortKey", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.cond_formatters.prebattle.ConditionFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.ConditionFormatter"
}

### gui.server_events.cond_formatters.prebattle.ConditionFormatter._getSortKey

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.ConditionFormatter"
}

### gui.server_events.cond_formatters.prebattle.ConditionFormatter.format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.ConditionFormatter"
}

### gui.server_events.cond_formatters.prebattle.ICON_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format", 
    "getConditionFormatter"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter.format

- Kind: method
- Signature: (self, conditions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter.getConditionFormatter

- Kind: method
- Signature: (self, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFormattedField", 
    "_packCondition", 
    "_packConditions", 
    "format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter._getFormattedField

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter._packCondition

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter._packConditions

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter.format

- Kind: method
- Signature: (self, conditions, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### gui.server_events.cond_formatters.prebattle.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.QUESTS"
}

### gui.server_events.cond_formatters.prebattle.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.QUESTS"
}

### gui.server_events.cond_formatters.prebattle.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.QUESTS"
}

### gui.server_events.cond_formatters.prebattle.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.QUESTS"
}

### gui.server_events.cond_formatters.prebattle.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.QUESTS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.RES_ICONS"
}

### gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_format", 
    "_packGui"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.MissionFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter._packGui

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter"
}

### gui.server_events.cond_formatters.prebattle.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.server_events.cond_formatters.prebattle.VERTICAL_SPACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.cond_formatters.prebattle._BattleBonusTypeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._BattleBonusTypeFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._BattleBonusTypeFormatter"
}

### gui.server_events.cond_formatters.prebattle._BattleCamouflageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._BattleCamouflageFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._BattleCamouflageFormatter"
}

### gui.server_events.cond_formatters.prebattle._BattleClanMembershipFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._BattleClanMembershipFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._BattleClanMembershipFormatter"
}

### gui.server_events.cond_formatters.prebattle._BattleMapFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._BattleMapFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._BattleMapFormatter"
}

### gui.server_events.cond_formatters.prebattle._BattleSquadFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._BattleSquadFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._BattleSquadFormatter"
}

### gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter"
}

### gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter"
}

### gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter._getTitle

- Kind: method
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter"
}

### gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDescription", 
    "_getIconKey", 
    "_getTitle"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter._getDescription

- Kind: method
- Signature: (self, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter"
}

### gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter._getIconKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter"
}

### gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter._getTitle

- Kind: method
- Signature: (cls, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter"
}

### gui.server_events.cond_formatters.prebattle._InstalledModulesGroupFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_format"
  ], 
  "bases": [
    "gui.server_events.cond_formatters.formatters.ConditionFormatter"
  ]
}

### gui.server_events.cond_formatters.prebattle._InstalledModulesGroupFormatter._format

- Kind: method
- Signature: (self, condition, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.cond_formatters.prebattle._InstalledModulesGroupFormatter"
}

### gui.server_events.cond_formatters.prebattle.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.prebattle.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.prebattle.packDescriptionField

- Kind: function
- Signature: (description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.cond_formatters.prebattle.packSimpleTitle

- Kind: function
- Signature: (title)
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

- gui.server_events.cond_formatters.prebattle.ConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.ConditionFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.ConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.ConditionFormatter._getSortKey (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.ConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.ConditionFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.ConditionFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter.getConditionFormatter (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsBattleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter._getFormattedField (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter._packCondition (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter._packConditions (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter.format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.MissionsPreBattleConditionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionsBattleConditionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.QUESTS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter._packGui (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle.SimpleMissionsFormatter — INHERITS → gui.server_events.cond_formatters.formatters.MissionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._BattleBonusTypeFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._BattleBonusTypeFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._BattleBonusTypeFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._BattleCamouflageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._BattleCamouflageFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._BattleCamouflageFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._BattleClanMembershipFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._BattleClanMembershipFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._BattleClanMembershipFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._BattleMapFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._BattleMapFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._BattleMapFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._BattleSquadFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._BattleSquadFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._BattleSquadFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._CorrespondedCamouflageFormatter — INHERITS → gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter._getDescription (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter._getIconKey (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter._getTitle (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._InstalledItemsConditionFormatter — INHERITS → gui.server_events.cond_formatters.formatters.SimpleMissionsFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle._InstalledModulesGroupFormatter — DECLARES_METHOD → gui.server_events.cond_formatters.prebattle._InstalledModulesGroupFormatter._format (Runtime class dictionary)
- gui.server_events.cond_formatters.prebattle._InstalledModulesGroupFormatter — INHERITS → gui.server_events.cond_formatters.formatters.ConditionFormatter (Runtime class __bases__)
- gui.server_events.cond_formatters.prebattle — IMPORTS → ArenaType (Runtime module namespace reference)
- gui.server_events.cond_formatters.prebattle — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.cond_formatters.prebattle — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.server_events.cond_formatters.prebattle — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.cond_formatters.prebattle — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:51Z | runtime_introspection | Read-only REPL inventory: 153 symbols and 149 relationships.
