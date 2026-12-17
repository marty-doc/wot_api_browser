# gui.battle_results.components.vehicles runtime API

- Module: gui.battle_results.components.vehicles
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:09Z
- Symbols: 495
- Resources: 0

## Runtime symbols

### gui.battle_results.components.vehicles

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "AllEpicVehicleStatValuesBlock", 
    "AllRegularVehicleStatValuesBlock", 
    "AllStrongholdVehicleStatValuesBlock", 
    "AvatarInfo", 
    "BATTLE_RESULTS", 
    "BadgeBlock", 
    "DEATH_REASON_ALIVE", 
    "EPIC_BATTLE_TEAM_ID", 
    "EpicTeamStatsBlock", 
    "EpicVehicleStatValuesBlock", 
    "EpicVehicleStatsBlock", 
    "ICONS_SIZES", 
    "ILobbyContext", 
    "ISettingsCore", 
    "NO_OWNER_DEATH_REASON_IDS", 
    "PersonalVehiclesEpicStatsBlock", 
    "PersonalVehiclesRankedStatsBlock", 
    "PersonalVehiclesRegularStatsBlock", 
    "PersonalVehiclesStrongholdStatsBlock", 
    "PropertyValue", 
    "R", 
    "RANKEDBATTLES_ALIASES", 
    "RES_ICONS", 
    "RankedResultsListItemStatsBlock", 
    "RankedResultsTeamDataStatsBlock", 
    "RankedResultsTeamPartDataStatsBlock", 
    "RankedResultsTeamStatsBlock", 
    "RankedVehicleStatValuesBlock", 
    "RegularTeamStatsBlock", 
    "RegularVehicleStatValuesBlock", 
    "RegularVehicleStatsBlock", 
    "StrongholdTeamStatsBlock", 
    "StrongholdVehicleStatValuesBlock", 
    "StrongholdVehicleStatsBlock", 
    "TeamPlayerNameBlock", 
    "TeamStatsBlock", 
    "TwoTeamsStatsBlock", 
    "USER_TAG", 
    "_STAT_STUN_FIELD_NAMES", 
    "_STAT_VALUES_VO_REPLACER", 
    "_getStunFilter", 
    "backport", 
    "base", 
    "dependency", 
    "fillKillerInfoBlock", 
    "getIconPath", 
    "getSmallIconPath", 
    "i18n", 
    "ranked", 
    "shared", 
    "sort_keys", 
    "style", 
    "text_styles"
  ]
}

### gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock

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

### gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock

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

### gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock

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

### gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.AvatarInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_AvatarInfo__accRank", 
    "_AvatarInfo__avatarDamageDealt", 
    "_AvatarInfo__avatarDamaged", 
    "_AvatarInfo__avatarKills", 
    "_AvatarInfo__badge", 
    "_AvatarInfo__badgesInfo", 
    "_AvatarInfo__extInfo", 
    "_AvatarInfo__fairplayViolations", 
    "_AvatarInfo__prevAccRank", 
    "_AvatarInfo__suffixBadge", 
    "_AvatarInfo__totalDamaged", 
    "accRank", 
    "avatarDamageDealt", 
    "avatarDamaged", 
    "avatarKills", 
    "badge", 
    "extensionInfo", 
    "getFullBadgeInfo", 
    "hasPenalties", 
    "prevAccRank", 
    "suffixBadge", 
    "totalDamaged"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

### gui.battle_results.components.vehicles.AvatarInfo.accRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.avatarDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.avatarDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.avatarKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.extensionInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.getFullBadgeInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/avatars.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.AvatarInfo.hasPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/reusable/avatars.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.AvatarInfo.prevAccRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.suffixBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.AvatarInfo.totalDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.AvatarInfo"
}

### gui.battle_results.components.vehicles.BATTLE_RESULTS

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

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsCalculation

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS", 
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

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsTimeLbl

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS", 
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

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipBody

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS", 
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

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS", 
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

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsLabel

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS", 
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

### gui.battle_results.components.vehicles.BATTLE_RESULTS.getVehicleDeadState

- Kind: method
- Signature: (cls, intType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.BATTLE_RESULTS", 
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

### gui.battle_results.components.vehicles.BadgeBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "content", 
    "icon", 
    "isAtlasSource", 
    "isDynamic", 
    "setRecord", 
    "sizeContent"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.BadgeBlock.content

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

### gui.battle_results.components.vehicles.BadgeBlock.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

### gui.battle_results.components.vehicles.BadgeBlock.isAtlasSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

### gui.battle_results.components.vehicles.BadgeBlock.isDynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

### gui.battle_results.components.vehicles.BadgeBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 858, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.BadgeBlock.sizeContent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.BadgeBlock"
}

### gui.battle_results.components.vehicles.DEATH_REASON_ALIVE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.components.vehicles.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.vehicles.EpicTeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.vehicles.TeamStatsBlock"
  ]
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_EpicVehicleStatValuesBlock__rawDamageAssistedStun", 
    "_EpicVehicleStatValuesBlock__rawStunNum", 
    "_filters", 
    "_isPersonal", 
    "_team", 
    "addFilters", 
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "destructiblesDamageDealt", 
    "directHits", 
    "directHitsReceived", 
    "equipmentDamageAssisted", 
    "equipmentDamageDealt", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getVO", 
    "noDamageDirectHitsReceived", 
    "piercingHits", 
    "piercingsReceived", 
    "setPersonal", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunNum", 
    "teamHitsDamage", 
    "teamSpecificStat", 
    "timesDestroyed"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.addFilters

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damagedKilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.destructiblesDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.directHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.equipmentDamageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.equipmentDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.piercingHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.setPersonal

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.teamHitsDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.teamSpecificStat

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.timesDestroyed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_EpicVehicleStatsBlock__allAdded", 
    "_processVehicles", 
    "_setVehicleInfo", 
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "getVO", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
  ]
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock._processVehicles

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock._setVehicleInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.achievements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.achievementsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.fortResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.hasSelectedBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPersonalSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPrematureLeave

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.playerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.playerRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.rankIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.realKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.squadIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.statValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.suffixBadgeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.suffixBadgeStripIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleShortName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleStatePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleStateSuffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.EpicVehicleStatsBlock.xpSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.EpicVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.ICONS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "X110", 
    "X220", 
    "X232", 
    "X24", 
    "X32", 
    "X320", 
    "X48", 
    "X550", 
    "X80"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_results.components.vehicles.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.vehicles.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

### gui.battle_results.components.vehicles.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext"
}

### gui.battle_results.components.vehicles.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.vehicles.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

### gui.battle_results.components.vehicles.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

### gui.battle_results.components.vehicles.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

### gui.battle_results.components.vehicles.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

### gui.battle_results.components.vehicles.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore"
}

### gui.battle_results.components.vehicles.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock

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

### gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock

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

### gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock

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

### gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock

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

### gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.PropertyValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PropertyValue(record, reusable)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "record", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.vehicles.PropertyValue._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue", 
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

### gui.battle_results.components.vehicles.PropertyValue._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PropertyValue object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue", 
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

### gui.battle_results.components.vehicles.PropertyValue._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PropertyValue object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue", 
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

### gui.battle_results.components.vehicles.PropertyValue.record

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue"
}

### gui.battle_results.components.vehicles.PropertyValue.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.vehicles.PropertyValue"
}

### gui.battle_results.components.vehicles.RANKEDBATTLES_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 206, 
  "attribute_names": [
    "ANIM_ACHIEVE_LADDER_POINT", 
    "ANIM_SHIELD_FULL_RENEW", 
    "ANIM_SHIELD_LOSE", 
    "ANIM_SHIELD_LOSE_FROM_FULL", 
    "ANIM_SHIELD_LOSE_STEP", 
    "ANIM_SHIELD_LOSE_STEP_FROM_FULL", 
    "ANIM_SHIELD_NOT_FULL", 
    "ANIM_SHIELD_ONE_RANK_STATES", 
    "ANIM_SHIELD_RENEW", 
    "AWARD_VIEW_DIVISION_STATE", 
    "AWARD_VIEW_LEAGUE_STATE", 
    "AWARD_VIEW_QUAL_BATTLES_STATE", 
    "AWARD_VIEW_QUAL_STATE", 
    "AWARD_VIEW_RANK_STATE", 
    "BACKGROUNDS", 
    "BACKGROUND_STATE_LOSE", 
    "BACKGROUND_STATE_NOTEFFECTIVE", 
    "BACKGROUND_STATE_TOP", 
    "BACKGROUND_STATE_TOP2", 
    "BATTLE_RESULTS_NEGATIVE_STATE", 
    "BATTLE_RESULTS_NORMAL_STATE", 
    "BATTLE_RESULTS_POSITIVE_STATE", 
    "BATTLE_RESULTS_SUB_TASK_UI", 
    "BLINK_BACKGROUND_SHOW", 
    "CURRENT", 
    "DIVISIONS_BRONZE", 
    "DIVISIONS_CLASSIFICATION", 
    "DIVISIONS_GOLD", 
    "DIVISIONS_ORDER", 
    "DIVISIONS_SILVER", 
    "DIVISION_RECEIVE_STATE", 
    "FINAL", 
    "FIRST_RANK_LOST_STATE", 
    "FIRST_RANK_REACHIVE_STATE", 
    "FIRST_RANK_RECEIVE_STATE", 
    "FUTURE", 
    "GUI_RB_INPUT_ANIMATION_01", 
    "GUI_RB_INPUT_ANIMATION_02", 
    "GUI_RB_INPUT_ANIMATION_03", 
    "GUI_RB_INPUT_RANK", 
    "GUI_RB_INPUT_RANK_BACK", 
    "GUI_RB_INPUT_RANK_MAX", 
    "GUI_RB_INPUT_RULE", 
    "LEAGUE_DECREASE_STATE", 
    "LEAGUE_IDLE_STATE", 
    "LEAGUE_INCREASE_STATE", 
    "LEAGUE_RECEIVE_STATE", 
    "LEAGUE_UPDATE_STATE", 
    "NEW_RANK_CONGRAT_STATE", 
    "NON_NEGATIVE_STANDOFFS", 
    "PAST_COMPLETED", 
    "PAST_MISSED", 
    "QUALIFICATION_REWARDS_VIEW_ALIAS", 
    "QUAL_DIVISION_FINISHED_STATE", 
    "QUAL_IDLE_STATE", 
    "RANKED_AWARD_RENDERER_ALIAS", 
    "RANKED_BATTLES_AWARD", 
    "RANKED_BATTLES_AWARD_UI", 
    "RANKED_BATTLES_BATTLE_RESULTS", 
    "RANKED_BATTLES_BATTLE_RESULTS_UI", 
    "RANKED_BATTLES_DIVISIONS_PROGRESS_UI", 
    "RANKED_BATTLES_DIVISIONS_QUALIFICATION_UI", 
    "RANKED_BATTLES_DIVISIONS_VIEW_UI", 
    "RANKED_BATTLES_INFO_ALIAS", 
    "RANKED_BATTLES_INTRO_ALIAS", 
    "RANKED_BATTLES_LEAGUES_VIEW_UI", 
    "RANKED_BATTLES_PAGE_ALIAS", 
    "RANKED_BATTLES_PAGE_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_RAITING_ALIAS", 
    "RANKED_BATTLES_RANG_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_LEAGUES_UI", 
    "RANKED_BATTLES_REWARDS_RANKS_UI", 
    "RANKED_BATTLES_REWARDS_SEASON_OFF_ALIAS", 
    "RANKED_BATTLES_REWARDS_UI", 
    "RANKED_BATTLES_REWARDS_YEAR_UI", 
    "RANKED_BATTLES_REWARD_LEAGUE_RENDERER_UI", 
    "RANKED_BATTLES_REWARD_RANK_RENDERER_UI", 
    "RANKED_BATTLES_SEASON_COMPLETE", 
    "RANKED_BATTLES_SEASON_COMPLETE_UI", 
    "RANKED_BATTLES_SEASON_GAP_VIEW_UI", 
    "RANKED_BATTLES_SHOP_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_ALIAS", 
    "RANKED_BATTLES_UNREACHABLE_VIEW_UI", 
    "RANKED_BATTLES_VIEW_ALIAS", 
    "RANKED_BATTLES_WEB_SEASON_GAP_ALIAS", 
    "RANKED_BATTLES_YEAR_RAITING_ALIAS", 
    "RANKED_BATTLE_PRIME_TIME", 
    "RANKED_BATTLE_RESULTS_WIDGET", 
    "RANKED_BATTLE_SHOP_LANDING", 
    "RANKED_BATTLE_YEAR_RATING_LANDING", 
    "RANKED_SEASON_AWARDS_RENDERER_ALIAS", 
    "RANKED_WEB_OVERLAY", 
    "RANK_ANIMATED_STATES", 
    "RANK_IDLE_STATE", 
    "RANK_INIT_STATE", 
    "RANK_LEFT_BACK_FLASH_STATES", 
    "RANK_LOST_STATE", 
    "RANK_REACHIVE_STATE", 
    "RANK_RECEIVE_STATE", 
    "SCORE_COUNTER_CHANGE", 
    "SEASON_COMPLETE_VIEW_DIVISION_STATE", 
    "SEASON_COMPLETE_VIEW_LEAGUE_STATE", 
    "SEASON_GAP_VIEW_DIVISION_STATE", 
    "SEASON_GAP_VIEW_LEAGUE_STATE", 
    "SHIELD_ANIMATED_STATES", 
    "SHIELD_COUNTER_CHANGE_STATES", 
    "SHIELD_DISABLED", 
    "SHIELD_ENABLED", 
    "SHIELD_END_NOT_VISIBLE_STATES", 
    "SHIELD_FULL_RENEW", 
    "SHIELD_FULL_RENEW_COUNTER", 
    "SHIELD_FULL_RENEW_END", 
    "SHIELD_HUGE_SIZES", 
    "SHIELD_LOSE", 
    "SHIELD_LOSE_COUNTER", 
    "SHIELD_LOSE_END", 
    "SHIELD_LOSE_STEP", 
    "SHIELD_LOSE_STEP_COUNTER", 
    "SHIELD_LOSE_STEP_END", 
    "SHIELD_NOT_VISIBLE_STATES", 
    "SHIELD_PART_BOTTOM", 
    "SHIELD_PART_LEFT", 
    "SHIELD_PART_RIGHT", 
    "SHIELD_PART_TOP", 
    "SHIELD_RENEW", 
    "SHIELD_RENEW_COUNTER", 
    "SHIELD_RENEW_END", 
    "SHIELD_RENEW_STATES", 
    "SOUND_AWARD_DIVISION", 
    "SOUND_AWARD_LEAGUE", 
    "SOUND_AWARD_QUALIFICATION", 
    "SOUND_AWARD_QUALIFICATION_STOP", 
    "SOUND_AWARD_RANK", 
    "SOUND_DIVISION_RECEIVE", 
    "SOUND_LEAGUE_DECREASE", 
    "SOUND_LEAGUE_INCREASE", 
    "SOUND_LEAGUE_RECEIVE", 
    "SOUND_RANK_FIRST_RECEIVE", 
    "SOUND_RANK_LAST_RECEIVE", 
    "SOUND_RANK_LOST", 
    "SOUND_RANK_LOST_POST_BATTLE", 
    "SOUND_RANK_NOTHING_POST_BATTLE", 
    "SOUND_RANK_REACHIVE", 
    "SOUND_RANK_REACHIVE_POST_BATTLE", 
    "SOUND_RANK_RECEIVE", 
    "SOUND_SEASON_COMPLETE_SHOW_AWARD", 
    "SOUND_SEASON_COMPLETE_SHOW_BTN", 
    "SOUND_SEASON_COMPLETE_SHOW_DIVISION", 
    "SOUND_SEASON_COMPLETE_SHOW_LEAGUE", 
    "SOUND_SEASON_COMPLETE_SHOW_RIBBON", 
    "SOUND_SHIELD_FULL_RENEW", 
    "SOUND_SHIELD_FULL_RENEW_POST_BATTLE", 
    "SOUND_SHIELD_LOSE", 
    "SOUND_SHIELD_LOSE_POST_BATTLE", 
    "SOUND_SHIELD_LOSE_STEP", 
    "SOUND_SHIELD_LOSE_STEP_POST_BATTLE", 
    "SOUND_SHIELD_RENEW", 
    "SOUND_SHIELD_RENEW_POST_BATTLE", 
    "SOUND_STEP_BONUS_POST_BATTLE", 
    "SOUND_STEP_BONUS_SHORT_POST_BATTLE", 
    "SOUND_STEP_LOST", 
    "SOUND_STEP_LOST_POST_BATTLE", 
    "SOUND_STEP_LOST_SHORT", 
    "SOUND_STEP_LOST_SHORT_POST_BATTLE", 
    "SOUND_STEP_RECEIVE", 
    "SOUND_STEP_RECEIVE_POST_BATTLE", 
    "SOUND_STEP_RECEIVE_SHORT", 
    "SOUND_STEP_RECEIVE_SHORT_POST_BATTLE", 
    "SOUND_WIDGET_OVER", 
    "STANDOFF_DOT", 
    "STANDOFF_INVISIBLE", 
    "STANDOFF_MINUS", 
    "STANDOFF_MINUS_BLIND", 
    "STANDOFF_PLUS", 
    "STANDOFF_PLUS_2", 
    "STANDOFF_RPOTECTED", 
    "STEP_JUST_LOST_SHORT_STATE", 
    "STEP_JUST_LOST_STATE", 
    "STEP_JUST_RECEIVED_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_BONUS_STATE", 
    "STEP_JUST_RECEIVED_SHORT_STATE", 
    "STEP_JUST_RECEIVED_STATE", 
    "STEP_LOST_BLINK_STATE", 
    "STEP_NOT_ANIMATED_STATES", 
    "STEP_NOT_RECEIVED_STATE", 
    "STEP_NOT_RECEIVED_STATES", 
    "STEP_RECEIVED_BLINK_BONUS_STATE", 
    "STEP_RECEIVED_BLINK_STATE", 
    "STEP_RECEIVED_BONUS_STATE", 
    "STEP_RECEIVED_POSITIVE_STATE", 
    "STEP_RECEIVED_STATE", 
    "STEP_RECEIVED_STATES", 
    "STEP_VALUE_EARN", 
    "STEP_VALUE_LOSE", 
    "STEP_VALUE_NO_CHANGE", 
    "SUBTASK_STATE_DIVISION", 
    "SUBTASK_STATE_LEAGUE", 
    "SUBTASK_STATE_RANK", 
    "SUBTASK_STATE_RANK_LOST", 
    "SUBTASK_STATE_STAGE", 
    "VEH_RANK_RECEIVE_STATE", 
    "WIDGET_BIG", 
    "WIDGET_HUGE", 
    "WIDGET_MEDIUM", 
    "WIDGET_SIZES", 
    "WIDGET_SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.vehicles.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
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

### gui.battle_results.components.vehicles.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "fakeName", 
    "fakeNameHuge", 
    "nickName", 
    "nickNameHuge", 
    "points", 
    "pointsHuge", 
    "selected", 
    "setRecord", 
    "settingsCore", 
    "standoff", 
    "tags"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeNameHuge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickNameHuge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.points

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.pointsHuge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.selected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.standoff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RankedResultsTeamDataStatsBlock__createListsAndSteps", 
    "_RankedResultsTeamDataStatsBlock__fillIncompleteTeam", 
    "_RankedResultsTeamDataStatsBlock__getIsWinTeam", 
    "_RankedResultsTeamDataStatsBlock__getPlayerListIndex", 
    "setRecord", 
    "teamList", 
    "title", 
    "titleAlpha"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__createListsAndSteps

- Kind: method
- Signature: (listsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "listsData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__fillIncompleteTeam

- Kind: method
- Signature: (membersCount, maxCount, lists, listsSteps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "membersCount", 
      "maxCount", 
      "lists", 
      "listsSteps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getIsWinTeam

- Kind: method
- Signature: (self, currentTeam, playerTeam, winTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currentTeam", 
      "playerTeam", 
      "winTeam"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getPlayerListIndex

- Kind: method
- Signature: (playerIndex, listsSteps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "playerIndex", 
      "listsSteps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.teamList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.titleAlpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "appendPlayer", 
    "backgroundBlink", 
    "backgroundType", 
    "capacity", 
    "getListCapacity", 
    "getPlayersNumber", 
    "icon", 
    "iconType", 
    "isColorBlind", 
    "isTopList", 
    "listData", 
    "setListBlink", 
    "setListResources", 
    "settingsCore"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.appendPlayer

- Kind: method
- Signature: (self, playerItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerItem"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundBlink

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.capacity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getListCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getPlayersNumber

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.iconType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isColorBlind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isTopList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.listData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock"
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListBlink

- Kind: method
- Signature: (self, isBlink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBlink"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "listInfo", 
      "isTopList"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.shared.BiDiStatsBlock"
  ]
}

### gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "hits", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage", 
    "xp", 
    "xpForAssist", 
    "xpForAttack", 
    "xpOther"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
  ]
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damagedKilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.hits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.teamHitsDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAssist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAttack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpOther

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularTeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.vehicles.TeamStatsBlock"
  ]
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_RegularVehicleStatValuesBlock__rawDamageAssistedStun", 
    "_RegularVehicleStatValuesBlock__rawStunNum", 
    "_filters", 
    "_isPersonal", 
    "addFilters", 
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "getVO", 
    "hits", 
    "lobbyContext", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "setPersonal", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.addFilters

- Kind: method
- Signature: (self, filters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filters"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damagedKilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.hits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.setPersonal

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.teamHitsDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_isObserver", 
    "_processVehicles", 
    "_setAchievements", 
    "_setBadge", 
    "_setPlayerInfo", 
    "_setTotalStats", 
    "_setVehicleInfo", 
    "_setVehicleState", 
    "_setVehiclesStats", 
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "setRecord", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._processVehicles

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setAchievements

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setBadge

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setPlayerInfo

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setTotalStats

- Kind: method
- Signature: (self, result, noPenalties)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "noPenalties"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleState

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehiclesStats

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievementsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.fortResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.hasSelectedBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonalSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPrematureLeave

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rankIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.realKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.squadIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.statValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeStripIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleShortName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStatePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStateSuffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xpSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdTeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.vehicles.TeamStatsBlock"
  ]
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "artilleryFortEquipDamageDealt", 
    "capturePoints", 
    "damageAssisted", 
    "damageAssistedStun", 
    "damageBlockedByArmor", 
    "damageDealt", 
    "damagedKilled", 
    "directHitsReceived", 
    "explosionHits", 
    "explosionHitsReceived", 
    "hits", 
    "mileage", 
    "noDamageDirectHitsReceived", 
    "piercingsReceived", 
    "setRecord", 
    "shots", 
    "sniperDamageDealt", 
    "spotted", 
    "stunDuration", 
    "stunNum", 
    "teamHitsDamage"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock"
  ]
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.artilleryFortEquipDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.capturePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssisted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssistedStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageBlockedByArmor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damagedKilled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.directHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.hits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.mileage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.noDamageDirectHitsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.piercingsReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.shots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.sniperDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.spotted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.teamHitsDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "achievements", 
    "achievementsCount", 
    "badge", 
    "damageDealt", 
    "deathReason", 
    "fortResource", 
    "hasSelectedBadge", 
    "intCD", 
    "isKilledByTeamKiller", 
    "isPersonal", 
    "isPersonalSquad", 
    "isPrematureLeave", 
    "isTeamKiller", 
    "killerID", 
    "kills", 
    "player", 
    "playerID", 
    "playerRank", 
    "rank", 
    "rankIcon", 
    "realKills", 
    "respawns", 
    "squadIndex", 
    "statValues", 
    "suffixBadgeIcon", 
    "suffixBadgeStripIcon", 
    "tkills", 
    "vehicleIcon", 
    "vehicleName", 
    "vehicleShortName", 
    "vehicleSort", 
    "vehicleState", 
    "vehicleStatePrefix", 
    "vehicleStateSuffix", 
    "vehicles", 
    "xp", 
    "xpSort"
  ], 
  "bases": [
    "gui.battle_results.components.vehicles.RegularVehicleStatsBlock"
  ]
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.achievements

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.achievementsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.damageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.deathReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.fortResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.hasSelectedBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.intCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isKilledByTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPersonal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPersonalSquad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPrematureLeave

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isTeamKiller

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.killerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.kills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.player

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.playerID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.playerRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.rankIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.realKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.respawns

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.squadIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.statValues

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.suffixBadgeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.suffixBadgeStripIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.tkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleShortName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleStatePrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleStateSuffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.xpSort

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock"
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clanLabel", 
    "fakeNameLabel", 
    "fullNameLabel", 
    "igrType", 
    "realNameLabel", 
    "regionLabel", 
    "setPlayerInfo", 
    "setRecord", 
    "tags"
  ], 
  "bases": [
    "gui.battle_results.components.shared.PlayerNameBlock"
  ]
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.clanLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.fakeNameLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.fullNameLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.igrType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.realNameLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.regionLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.setPlayerInfo

- Kind: method
- Signature: (self, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.TeamPlayerNameBlock.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.battle_results.components.vehicles.TeamPlayerNameBlock"
}

### gui.battle_results.components.vehicles.TeamStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamStatsBlock__class", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.vehicles.TeamStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.TeamStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.TwoTeamsStatsBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "addComponent", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.shared.BiDiStatsBlock"
  ]
}

### gui.battle_results.components.vehicles.TwoTeamsStatsBlock.addComponent

- Kind: method
- Signature: (self, index, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.TwoTeamsStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.TwoTeamsStatsBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.TwoTeamsStatsBlock", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "reusable"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.USER_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.vehicles.USER_TAG.filterAllContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.USER_TAG.filterClosedContactsTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.USER_TAG.filterSharedTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.USER_TAG.filterToRemoveTags

- Kind: method
- Signature: (cls, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.vehicles.USER_TAG", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/m_constants.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles._getStunFilter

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
    "filename": "scripts/client/gui/battle_results/components/vehicles.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.fillKillerInfoBlock

- Kind: function
- Signature: (vehicleStateBlock, deathReason, killerID, reusable, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehicleStateBlock", 
      "deathReason", 
      "killerID", 
      "reusable", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/components/personal.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.getIconPath

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2964, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.components.vehicles.getSmallIconPath

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3024, 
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

- gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.AllEpicVehicleStatValuesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.AllRegularVehicleStatValuesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.AllStrongholdVehicleStatValuesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_METHOD → gui.battle_results.components.vehicles.AvatarInfo.getFullBadgeInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_METHOD → gui.battle_results.components.vehicles.AvatarInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.accRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.avatarDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.avatarDamaged (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.avatarKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.extensionInfo (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.prevAccRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.suffixBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.components.vehicles.AvatarInfo.totalDamaged (Runtime property descriptor)
- gui.battle_results.components.vehicles.AvatarInfo — INHERITS → gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.components.vehicles.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.vehicles.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.vehicles.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.vehicles.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.components.vehicles.BATTLE_RESULTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.BadgeBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.BadgeBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.BadgeBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.BadgeBlock.content (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.BadgeBlock.icon (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.BadgeBlock.isAtlasSource (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.BadgeBlock.isDynamic (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.BadgeBlock.sizeContent (Runtime property descriptor)
- gui.battle_results.components.vehicles.BadgeBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.EpicTeamStatsBlock — INHERITS → gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.addFilters (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.setPersonal (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.destructiblesDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.directHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.equipmentDamageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.equipmentDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.piercingHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.teamSpecificStat (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock.timesDestroyed (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatValuesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatsBlock._processVehicles (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatsBlock._setVehicleInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.achievements (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.fortResource (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.intCD (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPersonal (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.killerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.kills (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.player (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.playerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.playerRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.rank (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.rankIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.realKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.respawns (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.squadIndex (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.statValues (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.tkills (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleName (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleState (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.vehicles (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.EpicVehicleStatsBlock.xpSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.EpicVehicleStatsBlock — INHERITS → gui.battle_results.components.vehicles.RegularVehicleStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.ICONS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.vehicles.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.components.vehicles.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.components.vehicles.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.components.vehicles.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.components.vehicles.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.applySetting (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.applySettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.clear (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.fini (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.getSetting (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.init (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.packSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_METHOD → gui.battle_results.components.vehicles.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.vehicles.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.vehicles.ISettingsCore.isReady (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.vehicles.ISettingsCore.options (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.vehicles.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore — DECLARES_PROPERTY → gui.battle_results.components.vehicles.ISettingsCore.storages (Runtime property descriptor)
- gui.battle_results.components.vehicles.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.PersonalVehiclesEpicStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.PersonalVehiclesRankedStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.PersonalVehiclesRegularStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.PersonalVehiclesStrongholdStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.PropertyValue — DECLARES_METHOD → gui.battle_results.components.vehicles.PropertyValue._asdict (Runtime class dictionary)
- gui.battle_results.components.vehicles.PropertyValue — DECLARES_METHOD → gui.battle_results.components.vehicles.PropertyValue._make (Runtime class dictionary)
- gui.battle_results.components.vehicles.PropertyValue — DECLARES_METHOD → gui.battle_results.components.vehicles.PropertyValue._replace (Runtime class dictionary)
- gui.battle_results.components.vehicles.PropertyValue — DECLARES_PROPERTY → gui.battle_results.components.vehicles.PropertyValue.record (Runtime property descriptor)
- gui.battle_results.components.vehicles.PropertyValue — DECLARES_PROPERTY → gui.battle_results.components.vehicles.PropertyValue.reusable (Runtime property descriptor)
- gui.battle_results.components.vehicles.PropertyValue — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.vehicles.RANKEDBATTLES_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getResource (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — DECLARES_METHOD → gui.battle_results.components.vehicles.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.battle_results.components.vehicles.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.fakeNameHuge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.nickNameHuge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.points (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.pointsHuge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.selected (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.standoff (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock.tags (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsListItemStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__createListsAndSteps (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__fillIncompleteTeam (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getIsWinTeam (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock._RankedResultsTeamDataStatsBlock__getPlayerListIndex (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.teamList (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.title (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock.titleAlpha (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamDataStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.appendPlayer (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getListCapacity (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.getPlayersNumber (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isTopList (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListBlink (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.setListResources (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundBlink (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.backgroundType (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.capacity (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.icon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.iconType (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.isColorBlind (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock.listData (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedResultsTeamPartDataStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedResultsTeamStatsBlock — INHERITS → gui.battle_results.components.shared.BiDiStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.hits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.mileage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAssist (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpForAttack (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock.xpOther (Runtime property descriptor)
- gui.battle_results.components.vehicles.RankedVehicleStatValuesBlock — INHERITS → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RegularTeamStatsBlock — INHERITS → gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.addFilters (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.setPersonal (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.hits (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.mileage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._processVehicles (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setAchievements (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setBadge (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setPlayerInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setTotalStats (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehicleState (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock._setVehiclesStats (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievements (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.fortResource (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.intCD (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonal (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.killerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.kills (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.player (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.playerRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rank (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.rankIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.realKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.respawns (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.squadIndex (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.statValues (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.tkills (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleState (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.vehicles (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.RegularVehicleStatsBlock.xpSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.RegularVehicleStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.StrongholdTeamStatsBlock — INHERITS → gui.battle_results.components.vehicles.TeamStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.artilleryFortEquipDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.capturePoints (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssisted (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageAssistedStun (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageBlockedByArmor (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.damagedKilled (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.directHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHits (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.explosionHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.hits (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.mileage (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.noDamageDirectHitsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.piercingsReceived (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.shots (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.sniperDamageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.spotted (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunDuration (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.stunNum (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock.teamHitsDamage (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatValuesBlock — INHERITS → gui.battle_results.components.vehicles.RegularVehicleStatValuesBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.achievements (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.achievementsCount (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.badge (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.damageDealt (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.deathReason (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.fortResource (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.hasSelectedBadge (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.intCD (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isKilledByTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPersonal (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPersonalSquad (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isPrematureLeave (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.isTeamKiller (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.killerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.kills (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.player (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.playerID (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.playerRank (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.rank (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.rankIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.realKills (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.respawns (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.squadIndex (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.statValues (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.suffixBadgeIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.suffixBadgeStripIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.tkills (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleIcon (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleName (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleShortName (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleState (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleStatePrefix (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicleStateSuffix (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.vehicles (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.xp (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock.xpSort (Runtime property descriptor)
- gui.battle_results.components.vehicles.StrongholdVehicleStatsBlock — INHERITS → gui.battle_results.components.vehicles.RegularVehicleStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.TeamPlayerNameBlock.setPlayerInfo (Runtime class dictionary)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.TeamPlayerNameBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.TeamPlayerNameBlock.clanLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.TeamPlayerNameBlock.fakeNameLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.TeamPlayerNameBlock.fullNameLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.TeamPlayerNameBlock.igrType (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.TeamPlayerNameBlock.realNameLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.TeamPlayerNameBlock.regionLabel (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — DECLARES_PROPERTY → gui.battle_results.components.vehicles.TeamPlayerNameBlock.tags (Runtime property descriptor)
- gui.battle_results.components.vehicles.TeamPlayerNameBlock — INHERITS → gui.battle_results.components.shared.PlayerNameBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.TeamStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.TeamStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.TeamStatsBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.TwoTeamsStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.TwoTeamsStatsBlock.addComponent (Runtime class dictionary)
- gui.battle_results.components.vehicles.TwoTeamsStatsBlock — DECLARES_METHOD → gui.battle_results.components.vehicles.TwoTeamsStatsBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.vehicles.TwoTeamsStatsBlock — INHERITS → gui.battle_results.components.shared.BiDiStatsBlock (Runtime class __bases__)
- gui.battle_results.components.vehicles.USER_TAG — DECLARES_METHOD → gui.battle_results.components.vehicles.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.USER_TAG — DECLARES_METHOD → gui.battle_results.components.vehicles.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.USER_TAG — DECLARES_METHOD → gui.battle_results.components.vehicles.USER_TAG.filterSharedTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.USER_TAG — DECLARES_METHOD → gui.battle_results.components.vehicles.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- gui.battle_results.components.vehicles.USER_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.vehicles — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → gui.battle_results.components.ranked (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → gui.battle_results.components.shared (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → gui.battle_results.components.style (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → gui.battle_results.reusable.sort_keys (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.vehicles — IMPORTS → helpers.i18n (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:09Z | runtime_introspection | Read-only REPL inventory: 495 symbols and 498 relationships.
