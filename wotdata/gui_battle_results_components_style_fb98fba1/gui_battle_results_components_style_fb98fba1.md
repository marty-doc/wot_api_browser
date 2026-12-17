# gui.battle_results.components.style runtime API

- Module: gui.battle_results.components.style
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:08Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.battle_results.components.style

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "EmptyStatRow", 
    "GroupMiddleLabelBlock", 
    "I18nDeathReason", 
    "IGR_TYPE", 
    "LINE_BRAKE_STR", 
    "MetersToKillometersItem", 
    "NORMAL_STAT_ROW", 
    "R", 
    "RedSlashedValuesBlock", 
    "SMALL_STAT_LINE", 
    "SlashedValuesBlock", 
    "StatRow", 
    "TwoItemsWithSlashBlock", 
    "WIDE_STAT_ROW", 
    "XpStatsItem", 
    "_DIFF_FORMAT", 
    "_LINE_FEED", 
    "_RedSlashedValueItem", 
    "_RedSlashedValuesMeta", 
    "_SPLASH_CHAR_EMPTY_STAT", 
    "_SPLASH_CHAR_NO_EMPTY_STAT", 
    "_STATS_INFOTIP_HEADER_FORMAT", 
    "_SlashedValueItem", 
    "_SlashedValuesMeta", 
    "_VEHICLE_STATE_PREFIX", 
    "_VEHICLE_STATE_SUFFIX", 
    "_makeModuleTooltipLabel", 
    "backport", 
    "base", 
    "getFractionalFormatIfNoEmpty", 
    "getIntegralFormatIfNoEmpty", 
    "getTooltipParamsStyle", 
    "getUnknownPlayerName", 
    "i18n", 
    "makeAOGASFactorValue", 
    "makeBadgeIcon", 
    "makeCreditsLabel", 
    "makeCriticalModuleTooltipLabel", 
    "makeCrystalLabel", 
    "makeDestroyedModuleTooltipLabel", 
    "makeFreeXpLabel", 
    "makeGoldLabel", 
    "makeHtmlString", 
    "makeI18nDeathReason", 
    "makeIGRBonusLabel", 
    "makeIGRBonusValue", 
    "makeIGRIcon", 
    "makeMarksOfMasteryText", 
    "makeMultiLineHtmlString", 
    "makeMultiXPFactorValue", 
    "makePercentLabel", 
    "makeRankedNickNameHugeValue", 
    "makeRankedNickNameValue", 
    "makeRankedPointHugeValue", 
    "makeRankedPointValue", 
    "makeRankedResultsTitle", 
    "makeStatRow", 
    "makeStatValue", 
    "makeTankmenTooltipLabel", 
    "makeTeamKillerText", 
    "makeTimeStatsVO", 
    "makeTooltip", 
    "makeXpLabel", 
    "markValueAsEmpty", 
    "markValueAsError", 
    "markVehicleAsTeamKiller", 
    "namedtuple", 
    "settings", 
    "text_styles"
  ]
}

### gui.battle_results.components.style.BATTLE_RESULTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 525, 
  "attribute_names": [
    "ALLVEHICLES", 
    "BATTLERATING_TOOLTIP_BETTER_BODY", 
    "BATTLERATING_TOOLTIP_BETTER_HEADER", 
    "BATTLERATING_TOOLTIP_USUAL_BODY", 
    "BATTLERATING_TOOLTIP_USUAL_HEADER", 
    "BATTLERATING_TOOLTIP_WORSE_BODY", 
    "BATTLERATING_TOOLTIP_WORSE_HEADER", 
    "BATTLERESULT_BATTLERATING_BETTER_HEADER", 
    "BATTLERESULT_BATTLERATING_NONE_HEADER", 
    "BATTLERESULT_BATTLERATING_USUAL_HEADER", 
    "BATTLERESULT_BATTLERATING_WORSE_HEADER", 
    "BATTLERESULT_COMP7LIGHT_TEAM_PRESTIGEPOINTS_BODY", 
    "BATTLERESULT_COMP7LIGHT_TEAM_PRESTIGEPOINTS_HEADER", 
    "BATTLERESULT_NAVIGATION_BATTLERESULTS", 
    "BATTLERESULT_NAVIGATION_FINANCIALREPORT", 
    "BATTLERESULT_NAVIGATION_MISSIONSPROGRESS", 
    "BATTLERESULT_NAVIGATION_TEAMEFFICIENCY", 
    "BATTLERESULT_TEAM_PRESTIGEPOINTS_BODY", 
    "BATTLERESULT_TEAM_PRESTIGEPOINTS_HEADER", 
    "COMMON_ARENA_FULLNAME", 
    "COMMON_ARENA_NAMEANDMODE", 
    "COMMON_BATTLEEFFICIENCYWITHOUTOREDERS_TITLE", 
    "COMMON_BATTLEEFFICIENCYWITHSKILLS_TITLE", 
    "COMMON_BATTLEEFFICIENCY_ALLIES", 
    "COMMON_BATTLEEFFICIENCY_ALLYBASE", 
    "COMMON_BATTLEEFFICIENCY_BASECAPTURE", 
    "COMMON_BATTLEEFFICIENCY_BASES", 
    "COMMON_BATTLEEFFICIENCY_ENEMYBASE", 
    "COMMON_BATTLEEFFICIENCY_NEUTRALBASE", 
    "COMMON_BATTLEEFFICIENCY_NOEFFICIENCY", 
    "COMMON_BATTLEEFFICIENCY_NONE", 
    "COMMON_BATTLEEFFICIENCY_TECHNIQUE", 
    "COMMON_BATTLEEFFICIENCY_TITLE", 
    "COMMON_BATTLEEFFICIENCY_UPPERCASED_TITLE", 
    "COMMON_BATTLETYPE_SORTIE", 
    "COMMON_CLANABBREV", 
    "COMMON_CREWMEMBER_DESCRIPTION", 
    "COMMON_CREWMEMBER_NEWSKILL", 
    "COMMON_DETAILS_BUYPREMIUMBTN", 
    "COMMON_DETAILS_CREDITSTITLE", 
    "COMMON_DETAILS_CRYSTAL", 
    "COMMON_DETAILS_GETPREMBTN", 
    "COMMON_DETAILS_NOPREMTITLE", 
    "COMMON_DETAILS_PREMIUMADVERTISING_BONUS", 
    "COMMON_DETAILS_PREMIUMADVERTISING_CREDITS", 
    "COMMON_DETAILS_PREMIUMPLUS_BONUS", 
    "COMMON_DETAILS_PREMIUMPLUS_CREDITS", 
    "COMMON_DETAILS_PREMIUMPLUS_PREMIUM", 
    "COMMON_DETAILS_PREMIUMPLUS_QUESTS", 
    "COMMON_DETAILS_PREMIUMPLUS_SQUAD", 
    "COMMON_DETAILS_PREMTITLE", 
    "COMMON_DETAILS_XPTITLE", 
    "COMMON_DETAILS_XPTITLESQUAD", 
    "COMMON_FITTING_PURCHASE", 
    "COMMON_FITTING_RESEARCH", 
    "COMMON_MAINFINISHREASONTITLE", 
    "COMMON_MISSIONS_NOPROGRESS_BUTTON", 
    "COMMON_MISSIONS_NOPROGRESS_DESCRIPTION", 
    "COMMON_MISSIONS_NOPROGRESS_HEADER", 
    "COMMON_NEWSKILLPREDICTION", 
    "COMMON_NOINCOME_ALERT_TEXT", 
    "COMMON_NOINCOME_ALERT_TITLE", 
    "COMMON_NOPROGRESS", 
    "COMMON_OVERTIMEFINISHREASONTITLE", 
    "COMMON_PLAYER_NAMEWITHCLAN", 
    "COMMON_PLUSBONUS_BONUSLEFTADDITIONALTEXT", 
    "COMMON_PLUSBONUS_EARNEDMESSAGE", 
    "COMMON_PLUSBONUS_EARNINGSINFORMATION", 
    "COMMON_PLUSBONUS_PREMIUMPLUSADD", 
    "COMMON_PLUSBONUS_WOTPLUS", 
    "COMMON_PLUSBONUS_WOTPREMIUM", 
    "COMMON_PLUSBONUS_YOUROCK", 
    "COMMON_PREMIUMBONUS", 
    "COMMON_PREMIUMBONUS_APPLIEDBONUS", 
    "COMMON_PREMIUMBONUS_APPLYBONUSBTN", 
    "COMMON_PREMIUMBONUS_BONUSLEFT", 
    "COMMON_PREMIUMBONUS_BONUSMULTIPLIER", 
    "COMMON_PREMIUMBONUS_DESCRIPTION", 
    "COMMON_PREMIUMBONUS_EARNMORE", 
    "COMMON_PREMIUMBONUS_EXPIREDBATTLERESULT", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENDISABLED", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENDISABLEDWITHINFO", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENENABLED", 
    "COMMON_PREMIUMBONUS_ISXPTOTMENENABLEDWITHINFO", 
    "COMMON_PREMIUMBONUS_RULE", 
    "COMMON_PREMIUMBONUS_TANKMENSTATECHANGED", 
    "COMMON_PREMIUMBONUS_TANKMENSTATECHANGEDWITHINFO", 
    "COMMON_PREMIUMBONUS_TANKSTATECHANGED", 
    "COMMON_PREMIUMBONUS_TANKSTATECHANGEDWITHINFO", 
    "COMMON_PREMIUMBONUS_UNAVAILABLE", 
    "COMMON_PROGRESSTITLE", 
    "COMMON_QUESTS_NOPROGRESS", 
    "COMMON_RESEARCHPREDICTION", 
    "COMMON_RESULTSSHAREBTN", 
    "COMMON_STARTTIME", 
    "COMMON_TOOLTIP_ARMOR_DESCRIPTION", 
    "COMMON_TOOLTIP_ARMOR_HEADER", 
    "COMMON_TOOLTIP_ARMOR_PART1", 
    "COMMON_TOOLTIP_ARMOR_PART2", 
    "COMMON_TOOLTIP_ARMOR_PART3", 
    "COMMON_TOOLTIP_ASSIST_DESCRIPTION", 
    "COMMON_TOOLTIP_ASSIST_HEADER", 
    "COMMON_TOOLTIP_ASSIST_PART1", 
    "COMMON_TOOLTIP_ASSIST_PART2", 
    "COMMON_TOOLTIP_ASSIST_TOTAL", 
    "COMMON_TOOLTIP_CAPTURE_DESCRIPTION", 
    "COMMON_TOOLTIP_CAPTURE_HEADER", 
    "COMMON_TOOLTIP_CAPTURE_TOTALPOINTS", 
    "COMMON_TOOLTIP_COUNTER", 
    "COMMON_TOOLTIP_COUNTER_FORENEMY", 
    "COMMON_TOOLTIP_COUNTER_NOITEMS", 
    "COMMON_TOOLTIP_CRITS_CRITDAMAGE", 
    "COMMON_TOOLTIP_CRITS_CRITDESTRUCTION", 
    "COMMON_TOOLTIP_CRITS_CRITWOUND", 
    "COMMON_TOOLTIP_CRITS_DESCRIPTION", 
    "COMMON_TOOLTIP_CRITS_HEADER", 
    "COMMON_TOOLTIP_CRITS_TOTAL", 
    "COMMON_TOOLTIP_DAMAGE_DESCRIPTION", 
    "COMMON_TOOLTIP_DAMAGE_HEADER", 
    "COMMON_TOOLTIP_DAMAGE_PART1", 
    "COMMON_TOOLTIP_DAMAGE_PART2", 
    "COMMON_TOOLTIP_DEFENCE_DESCRIPTION", 
    "COMMON_TOOLTIP_DEFENCE_HEADER", 
    "COMMON_TOOLTIP_DEFENCE_TOTALPOINTS", 
    "COMMON_TOOLTIP_KILL0_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL1_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL2_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL3_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL4_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL5_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL6_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL7_DESCRIPTION", 
    "COMMON_TOOLTIP_KILLCOMMON_DESCRIPTION", 
    "COMMON_TOOLTIP_KILL_HEADER", 
    "COMMON_TOOLTIP_PARAMS_VAL", 
    "COMMON_TOOLTIP_PARAMS_VAL_SECONDS", 
    "COMMON_TOOLTIP_SPOTTED_DESCRIPTION", 
    "COMMON_TOOLTIP_SPOTTED_HEADER", 
    "COMMON_TOOLTIP_STUN_DESCRIPTION", 
    "COMMON_TOOLTIP_STUN_HEADER", 
    "COMMON_TOOLTIP_STUN_PART1", 
    "COMMON_TOOLTIP_STUN_PART2", 
    "COMMON_TOOLTIP_STUN_PART3", 
    "COMMON_TOOLTIP_TEAMKILL0_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL1_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL2_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL3_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL4_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL5_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL_1_DESCRIPTION", 
    "COMMON_TOOLTIP_TEAMKILL_HEADER", 
    "COMMON_TOOLTIP_XPTITLESQUAD", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART1", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART2", 
    "COMMON_TOTALTOOLTIP_ARMOR_PART3", 
    "COMMON_TOTALTOOLTIP_ASSIST_PART1", 
    "COMMON_TOTALTOOLTIP_ASSIST_PART2", 
    "COMMON_TOTALTOOLTIP_ASSIST_TOTAL", 
    "COMMON_TOTALTOOLTIP_DAMAGE_PART1", 
    "COMMON_TOTALTOOLTIP_DAMAGE_PART2", 
    "COMMON_TOTALTOOLTIP_STUN_PART1", 
    "COMMON_TOTALTOOLTIP_STUN_PART2", 
    "COMMON_TOTALTOOLTIP_STUN_PART3", 
    "COMMON_VEHICLESTATE_ALIVE", 
    "COMMON_VEHICLESTATE_DEAD0", 
    "COMMON_VEHICLESTATE_DEAD0_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD0_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD1", 
    "COMMON_VEHICLESTATE_DEAD12", 
    "COMMON_VEHICLESTATE_DEAD13", 
    "COMMON_VEHICLESTATE_DEAD1_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD1_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD2", 
    "COMMON_VEHICLESTATE_DEAD27", 
    "COMMON_VEHICLESTATE_DEAD29", 
    "COMMON_VEHICLESTATE_DEAD2_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD2_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD3", 
    "COMMON_VEHICLESTATE_DEAD30", 
    "COMMON_VEHICLESTATE_DEAD30_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD30_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD35", 
    "COMMON_VEHICLESTATE_DEAD3_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD3_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD4", 
    "COMMON_VEHICLESTATE_DEAD5", 
    "COMMON_VEHICLESTATE_DEAD5_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD5_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD6", 
    "COMMON_VEHICLESTATE_DEAD7", 
    "COMMON_VEHICLESTATE_DEAD7_WITH_KILLERNAME", 
    "COMMON_VEHICLESTATE_DEAD7_WITH_KILLERNAME_AND_CLAN", 
    "COMMON_VEHICLESTATE_DEAD_ENUM", 
    "COMMON_VEHICLESTATE_PREMATURELEAVE", 
    "COMMON_VEHICLESTATE_VICTORY", 
    "COM

### gui.battle_results.components.style.BATTLE_RESULTS.getDetailsCalculation

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "statName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BATTLE_RESULTS.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.BATTLE_RESULTS.getDetailsTimeLbl

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "statName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BATTLE_RESULTS.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipBody

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "statName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BATTLE_RESULTS.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "statName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BATTLE_RESULTS.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsLabel

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "statName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BATTLE_RESULTS.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.BATTLE_RESULTS.getVehicleDeadState

- Kind: method
- Signature: (cls, intType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "intType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/BATTLE_RESULTS.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.EmptyStatRow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.style.StatRow"
  ]
}

### gui.battle_results.components.style.GroupMiddleLabelBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.base.DirectStatsItem"
  ]
}

### gui.battle_results.components.style.I18nDeathReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

I18nDeathReason(i18nString, prefix, suffix)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "i18nString", 
    "prefix", 
    "suffix"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.style.I18nDeathReason._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.I18nDeathReason", 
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

### gui.battle_results.components.style.I18nDeathReason._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new I18nDeathReason object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.I18nDeathReason", 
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

### gui.battle_results.components.style.I18nDeathReason._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new I18nDeathReason object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.I18nDeathReason", 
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

### gui.battle_results.components.style.I18nDeathReason.i18nString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

### gui.battle_results.components.style.I18nDeathReason.prefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

### gui.battle_results.components.style.I18nDeathReason.suffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

### gui.battle_results.components.style.IGR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

### gui.battle_results.components.style.LINE_BRAKE_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style.MetersToKillometersItem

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

### gui.battle_results.components.style.MetersToKillometersItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.MetersToKillometersItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.NORMAL_STAT_ROW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style.RedSlashedValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.style.TwoItemsWithSlashBlock"
  ]
}

### gui.battle_results.components.style.SMALL_STAT_LINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style.SlashedValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.style.TwoItemsWithSlashBlock"
  ]
}

### gui.battle_results.components.style.StatRow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "column1", 
    "column2", 
    "column3", 
    "column4", 
    "getVO", 
    "label", 
    "lineType", 
    "setRecord", 
    "text"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.style.StatRow.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.StatRow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.StatRow.setRecord

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.StatRow", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "record", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.TwoItemsWithSlashBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clone", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.style.TwoItemsWithSlashBlock.clone

- Kind: method
- Signature: (self, *exclude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.TwoItemsWithSlashBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_results.components.style.TwoItemsWithSlashBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.TwoItemsWithSlashBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.WIDE_STAT_ROW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style.XpStatsItem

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

### gui.battle_results.components.style.XpStatsItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style.XpStatsItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style._DIFF_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style._LINE_FEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style._RedSlashedValueItem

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

### gui.battle_results.components.style._RedSlashedValueItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style._RedSlashedValueItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style._RedSlashedValuesMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "generateVO", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.ListMeta"
  ]
}

### gui.battle_results.components.style._RedSlashedValuesMeta.generateVO

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style._RedSlashedValuesMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style._RedSlashedValuesMeta.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style._RedSlashedValuesMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style._SPLASH_CHAR_NO_EMPTY_STAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style._STATS_INFOTIP_HEADER_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style._SlashedValueItem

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

### gui.battle_results.components.style._SlashedValueItem._convert

- Kind: method
- Signature: (self, value, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style._SlashedValueItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style._SlashedValuesMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "generateVO", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.ListMeta"
  ]
}

### gui.battle_results.components.style._SlashedValuesMeta.generateVO

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style._SlashedValuesMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style._SlashedValuesMeta.registerComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.style._SlashedValuesMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style._VEHICLE_STATE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style._VEHICLE_STATE_SUFFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.components.style._makeModuleTooltipLabel

- Kind: function
- Signature: (module, suffix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "module", 
      "suffix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.getFractionalFormatIfNoEmpty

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
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.getIntegralFormatIfNoEmpty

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
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.getTooltipParamsStyle

- Kind: function
- Signature: (paramKey=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "paramKey"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.getUnknownPlayerName

- Kind: function
- Signature: (isEnemy=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "isEnemy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeAOGASFactorValue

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
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeBadgeIcon

- Kind: function
- Signature: (badge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "badge"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeCreditsLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "value", 
      "canBeFaded", 
      "isDiff", 
      "useBigIcon", 
      "forceFade"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeCriticalModuleTooltipLabel

- Kind: function
- Signature: (module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "module"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeCrystalLabel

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
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeDestroyedModuleTooltipLabel

- Kind: function
- Signature: (module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "module"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeFreeXpLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value", 
      "canBeFaded", 
      "forceFade"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeGoldLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value", 
      "canBeFaded", 
      "isDiff", 
      "forceFade"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "path", 
      "key", 
      "ctx"
    ], 
    "code_flags": 16459, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/__init__.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_results.components.style.makeI18nDeathReason

- Kind: function
- Signature: (deathReason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "deathReason"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeIGRBonusLabel

- Kind: function
- Signature: (igrIcon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "igrIcon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeIGRBonusValue

- Kind: function
- Signature: (factor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "factor"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeIGRIcon

- Kind: function
- Signature: (igrType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "igrType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeMarksOfMasteryText

- Kind: function
- Signature: (marksOfMastery, totalVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "marksOfMastery", 
      "totalVehicles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeMultiLineHtmlString

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seq"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeMultiXPFactorValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "useFreeXPStyle"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makePercentLabel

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
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeRankedNickNameHugeValue

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeRankedNickNameValue

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeRankedPointHugeValue

- Kind: function
- Signature: (pointsValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pointsValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeRankedPointValue

- Kind: function
- Signature: (pointsValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pointsValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeRankedResultsTitle

- Kind: function
- Signature: (title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "title"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeStatRow

- Kind: function
- Signature: (label=, labelArgs=, column1=, column2=, column3=, column4=, htmlKey=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "label", 
      "labelArgs", 
      "column1", 
      "column2", 
      "column3", 
      "column4", 
      "htmlKey"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeStatValue

- Kind: function
- Signature: (field, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "field", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeTankmenTooltipLabel

- Kind: function
- Signature: (role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeTeamKillerText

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeTimeStatsVO

- Kind: function
- Signature: (field, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "field", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.makeXpLabel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "value", 
      "canBeFaded", 
      "isDiff", 
      "useBigIcon", 
      "forceFade"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.markValueAsEmpty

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
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.markValueAsError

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
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.markVehicleAsTeamKiller

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/style.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.style.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.components.style.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.style.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.style.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.style.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.style.EmptyStatRow — INHERITS → gui.battle_results.components.style.StatRow (Runtime class __bases__)
- gui.battle_results.components.style.GroupMiddleLabelBlock — INHERITS → gui.battle_results.components.base.DirectStatsItem (Runtime class __bases__)
- gui.battle_results.components.style.I18nDeathReason — DECLARES_METHOD → gui.battle_results.components.style.I18nDeathReason._asdict (Runtime class dictionary)
- gui.battle_results.components.style.I18nDeathReason — DECLARES_METHOD → gui.battle_results.components.style.I18nDeathReason._make (Runtime class dictionary)
- gui.battle_results.components.style.I18nDeathReason — DECLARES_METHOD → gui.battle_results.components.style.I18nDeathReason._replace (Runtime class dictionary)
- gui.battle_results.components.style.I18nDeathReason — DECLARES_PROPERTY → gui.battle_results.components.style.I18nDeathReason.i18nString (Runtime property descriptor)
- gui.battle_results.components.style.I18nDeathReason — DECLARES_PROPERTY → gui.battle_results.components.style.I18nDeathReason.prefix (Runtime property descriptor)
- gui.battle_results.components.style.I18nDeathReason — DECLARES_PROPERTY → gui.battle_results.components.style.I18nDeathReason.suffix (Runtime property descriptor)
- gui.battle_results.components.style.I18nDeathReason — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.style.MetersToKillometersItem — DECLARES_METHOD → gui.battle_results.components.style.MetersToKillometersItem._convert (Runtime class dictionary)
- gui.battle_results.components.style.MetersToKillometersItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style.RedSlashedValuesBlock — INHERITS → gui.battle_results.components.style.TwoItemsWithSlashBlock (Runtime class __bases__)
- gui.battle_results.components.style.SlashedValuesBlock — INHERITS → gui.battle_results.components.style.TwoItemsWithSlashBlock (Runtime class __bases__)
- gui.battle_results.components.style.StatRow — DECLARES_METHOD → gui.battle_results.components.style.StatRow.getVO (Runtime class dictionary)
- gui.battle_results.components.style.StatRow — DECLARES_METHOD → gui.battle_results.components.style.StatRow.setRecord (Runtime class dictionary)
- gui.battle_results.components.style.StatRow — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style.TwoItemsWithSlashBlock — DECLARES_METHOD → gui.battle_results.components.style.TwoItemsWithSlashBlock.clone (Runtime class dictionary)
- gui.battle_results.components.style.TwoItemsWithSlashBlock — DECLARES_METHOD → gui.battle_results.components.style.TwoItemsWithSlashBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.style.TwoItemsWithSlashBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.style.XpStatsItem — DECLARES_METHOD → gui.battle_results.components.style.XpStatsItem._convert (Runtime class dictionary)
- gui.battle_results.components.style.XpStatsItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style._RedSlashedValueItem — DECLARES_METHOD → gui.battle_results.components.style._RedSlashedValueItem._convert (Runtime class dictionary)
- gui.battle_results.components.style._RedSlashedValueItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style._RedSlashedValuesMeta — DECLARES_METHOD → gui.battle_results.components.style._RedSlashedValuesMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.style._RedSlashedValuesMeta — DECLARES_METHOD → gui.battle_results.components.style._RedSlashedValuesMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.style._RedSlashedValuesMeta — INHERITS → gui.battle_results.components.base.ListMeta (Runtime class __bases__)
- gui.battle_results.components.style._SlashedValueItem — DECLARES_METHOD → gui.battle_results.components.style._SlashedValueItem._convert (Runtime class dictionary)
- gui.battle_results.components.style._SlashedValueItem — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style._SlashedValuesMeta — DECLARES_METHOD → gui.battle_results.components.style._SlashedValuesMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.style._SlashedValuesMeta — DECLARES_METHOD → gui.battle_results.components.style._SlashedValuesMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.style._SlashedValuesMeta — INHERITS → gui.battle_results.components.base.ListMeta (Runtime class __bases__)
- gui.battle_results.components.style — IMPORTS → gui.Scaleform.settings (Runtime module namespace reference)
- gui.battle_results.components.style — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.style — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.style — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.style — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:08Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 43 relationships.
