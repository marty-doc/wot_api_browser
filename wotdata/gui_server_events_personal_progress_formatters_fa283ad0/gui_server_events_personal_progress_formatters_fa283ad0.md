# gui.server_events.personal_progress.formatters runtime API

- Module: gui.server_events.personal_progress.formatters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:24Z
- Symbols: 164
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress.formatters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "DISPLAY_TYPE", 
    "DetailedProgressFormatter", 
    "LobbyProgressStorage", 
    "MULTIPLIER_SCOPE", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_30", 
    "PMAwardScreenConditionsFormatter", 
    "PMCardConditionsFormatter", 
    "PMTooltipConditionsFormatters", 
    "PM_BRANCH", 
    "PostBattleConditionsFormatter", 
    "PostBattleProgressStorage", 
    "ProgressesFormatter", 
    "QUEST_PROGRESS_BASE", 
    "QUEST_PROGRESS_STATE", 
    "R", 
    "RES_ICONS", 
    "backport", 
    "findFirst", 
    "first", 
    "i18n", 
    "makeTooltip", 
    "namedtuple", 
    "text_styles", 
    "typing"
  ]
}

### gui.server_events.personal_progress.formatters.BATTLE_RESULTS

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

### gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getDetailsCalculation

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.BATTLE_RESULTS", 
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

### gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getDetailsTimeLbl

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.BATTLE_RESULTS", 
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

### gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getTeamStatsInfotipBody

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.BATTLE_RESULTS", 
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

### gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.BATTLE_RESULTS", 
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

### gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getTeamStatsLabel

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.BATTLE_RESULTS", 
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

### gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getVehicleDeadState

- Kind: method
- Signature: (cls, intType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.BATTLE_RESULTS", 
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

### gui.server_events.personal_progress.formatters.DISPLAY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.formatters.DetailedProgressFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_makeBodyProgressData", 
    "hasProgressForReset"
  ], 
  "bases": [
    "gui.server_events.personal_progress.formatters.ProgressesFormatter"
  ]
}

### gui.server_events.personal_progress.formatters.DetailedProgressFormatter._makeBodyProgressData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.DetailedProgressFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progress", 
      "isLastProgress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.DetailedProgressFormatter.hasProgressForReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.DetailedProgressFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.LobbyProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getCurrentScope", 
    "_getMetricsVisitors", 
    "getBodyProgresses", 
    "getHeaderProgresses", 
    "getUniqueCompletionRequirement", 
    "markAsCompleted"
  ], 
  "bases": [
    "gui.server_events.personal_progress.storage.ClientProgressStorage"
  ]
}

### gui.server_events.personal_progress.formatters.LobbyProgressStorage._getCurrentScope

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.LobbyProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/storage.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.LobbyProgressStorage._getMetricsVisitors

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.LobbyProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/storage.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.LobbyProgressStorage.getBodyProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.LobbyProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/storage.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.LobbyProgressStorage.getHeaderProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.LobbyProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/storage.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.LobbyProgressStorage.getUniqueCompletionRequirement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.LobbyProgressStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/storage.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.LobbyProgressStorage.markAsCompleted

- Kind: method
- Signature: (self, isCompleted, isFullCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.LobbyProgressStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isCompleted", 
      "isFullCompleted"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/storage.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.MULTIPLIER_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CARD", 
    "POST_BATTLE"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 260, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE",

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "mpType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS_30

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 269, 
  "attribute_names": [
    "CAMPAIGNSELECTOR_COMPLETEDALL_SUBTITLE", 
    "CAMPAIGNSELECTOR_COMPLETEDALL_TITLE", 
    "CAMPAIGNSELECTOR_LOCKED", 
    "CAMPAIGNSELECTOR_OPERATION_TOOLTIP_LOCKED", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_BUTTON_TOOLTIP", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_COMPLETED_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_ACTIVATE", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGN", 
    "CAMPAIGNSELECTOR_STATUS_TEXT_SWITCHCAMPAIGNS", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_FIRSTTWO", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_THIRD", 
    "CAMPAIGNSELECTOR_STATUS_TOOLTIP_TITLE", 
    "COMMON_CATEGORY_ASSAULT", 
    "COMMON_CATEGORY_SNIPER", 
    "COMMON_CATEGORY_SUPPORT", 
    "COMMON_ROLE_ASSAULT", 
    "COMMON_ROLE_BREAKTHROUGH", 
    "COMMON_ROLE_SNIPER", 
    "COMMON_ROLE_SUPPORT", 
    "COMMON_ROLE_UNIVERSAL", 
    "CONDITIONS_REQUIREDVEHICLE_BOTTOMLABEL", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T10_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T8_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S3_T9_VEHELEMENT_9", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_1", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_10", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_11", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_12", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_13", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_14", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_15", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_2", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_3", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_4", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_5", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_6", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_7", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_8", 
    "DETAIL_DESCR_HISTORICAL_S4_T11_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T10_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T8_VEHELEMENT_9", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_1", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_10", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_11", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_12", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_13", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_14", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_15", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_2", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_3", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_4", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_5", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_6", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_7", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_8", 
    "DETAIL_NAME_S3_T9_VEHELEMENT_9", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_1", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_10", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_11", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_12", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_13", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_14", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_15", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_2", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_3", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_4", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_5", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_6", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_7", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_8", 
    "DETAIL_NAME_S4_T11_VEHELEMENT_9", 
    "MAIN_ADDITIONALMISSION_TEXT_COMPLETED", 
    "MAIN_ADDITIONALMISSION_TEXT_DAILY", 
    "MAIN_ADDITIONALMISSION_TEXT_WEEKLY", 
    "MAIN_ADDITIONALMISSION_TITLE_DAILY", 
    "MAIN_ADDITIONALMISSION_TITLE_WEEKLY", 
    "MAIN_ASSEMBLING_COMPONENT", 
    "MAIN_BANNER_TITLE", 
    "MAIN_CHAIN_ALL_NAME_ENUM", 
    "MAIN_CHAIN_ASSAULT_NAME", 
    "MAIN_CHAIN_SNIPER_NAME", 
    "MAIN_CHAIN_SUPPORT_NAME", 
    "MAIN_COMPLETE_BUTTON", 
    "MAIN_COMPLETE_DESCRIPTION_CAMPAIGNFINISHED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETED", 
    "MAIN_COMPLETE_DESCRIPTION_NOTALLCOMPLETEDWITHHONOR", 
    "MAIN_COMPLETE_TITLE", 
    "MAIN_MENUITEM_STATE_ACTIVE", 
    "MAIN_MENUITEM_STATE_AVAILABLE", 
    "MAIN_MENUITEM_STATE_COMPLETED", 
    "MAIN_MENUITEM_STATE_COMPLETEDWITHHONORS", 
    "MAIN_MENUITEM_STATE_UNAVAILABLE", 
    "MAIN_MENUITEM_TOOLTIP_VIDEOINTRO", 
    "MAIN_MISSIONS_BUTTON_TOOLTIP_TOACTIVEMISSION", 
    "MAIN_MISSIONS_CARD_TOOLTIP_DONE", 
    "MAIN_MISSIONS_CARD_TOOLTIP_LOCKED", 
    "MAIN_MISSIONS_CATEGORY_DESCRIPTION", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_ASSAULT", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SNIPER", 
    "MAIN_MISSIONS_CATEGORY_VEHICLES_SUPPORT", 
    "MAIN_MISSION_COUNTER", 
    "MAIN_MISSION_MISSION_QUEST_SEPARATOR", 
    "MAIN_MISSION_SUBTITLE", 
    "MAIN_MISSION_TEXT_ALERT", 
    "MAIN_MISSION_TEXT_COMPLETED", 
    "MAIN_OPERATION_BUTTON_A

### gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS_30.chainNameByRole

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS_30", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/PERSONAL_MISSIONS_30.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ADD_PROGRESS_DATA", 
    "ADD_VALUE_DATA", 
    "MAIN_PROGRESS_DATA", 
    "MAIN_VALUE_DATA", 
    "_getIcon", 
    "_getIterateData", 
    "_getValueData", 
    "_makeBodyProgressData", 
    "getConditionsData"
  ], 
  "bases": [
    "gui.server_events.personal_progress.formatters.ProgressesFormatter"
  ]
}

### gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._getIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._getIterateData

- Kind: method
- Signature: (self, headerProgress, bodyProgresses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "headerProgress", 
      "bodyProgresses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._getValueData

- Kind: method
- Signature: (self, progresses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progresses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._makeBodyProgressData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progress", 
      "isLastProgress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter.getConditionsData

- Kind: method
- Signature: (self, main, add)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "main", 
      "add"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PMCardConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.personal_progress.formatters.DetailedProgressFormatter"
  ]
}

### gui.server_events.personal_progress.formatters.PMTooltipConditionsFormatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CONDITION", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.formatters.PMTooltipConditionsFormatters.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PMTooltipConditionsFormatters", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "event", 
      "isMain", 
      "isForNewTooltip"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_PostBattleConditionsFormatter__event", 
    "_PostBattleConditionsFormatter__getPureConditionStatusValues", 
    "_PostBattleConditionsFormatter__getPureConditionsData", 
    "_PostBattleConditionsFormatter__getTitleStatusValues", 
    "_PostBattleConditionsFormatter__packBlock", 
    "_PostBattleConditionsFormatter__packCondition", 
    "_PostBattleConditionsFormatter__packStatusText", 
    "_PostBattleConditionsFormatter__packTitle", 
    "_PostBattleConditionsFormatter__storage", 
    "_PostBattleConditionsFormatter__wasFailed", 
    "_PostBattleConditionsFormatter__wasMultiplied", 
    "getConditionsData", 
    "getFailedDescription", 
    "getMultiplierDescription"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionStatusValues

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionsData

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getTitleStatusValues

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packBlock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "statusValues"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "conditionText", 
      "statusValues"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packStatusText

- Kind: method
- Signature: (self, statusConditionValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "statusConditionValues"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "titleText", 
      "titleStatusValues"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter.getConditionsData

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter.getFailedDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter.getMultiplierDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.PostBattleProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMetricsVisitors"
  ], 
  "bases": [
    "gui.server_events.personal_progress.storage.LobbyProgressStorage"
  ]
}

### gui.server_events.personal_progress.formatters.PostBattleProgressStorage._getMetricsVisitors

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.PostBattleProgressStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/storage.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.ProgressesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ProgressesFormatter__addDummyHeaderProgress", 
    "_ProgressesFormatter__addUniqueHeaderProgress", 
    "_bodyFormat", 
    "_dummyHeaderType", 
    "_makeBodyProgressData", 
    "_storage", 
    "bodyFormat", 
    "headerFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.formatters.ProgressesFormatter._ProgressesFormatter__addDummyHeaderProgress

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.ProgressesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.ProgressesFormatter._ProgressesFormatter__addUniqueHeaderProgress

- Kind: method
- Signature: (self, isCompleted, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.ProgressesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isCompleted", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.ProgressesFormatter._bodyFormat

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.ProgressesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.ProgressesFormatter._makeBodyProgressData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.ProgressesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "progress", 
      "isLastProgress"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.ProgressesFormatter.bodyFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.ProgressesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isMain"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.ProgressesFormatter.headerFormat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.ProgressesFormatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isMain", 
      "isCompleted", 
      "isBranchWithoutAwardListQuests"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/server_events/personal_progress/formatters.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.QUEST_PROGRESS_BASE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 100, 
  "attribute_names": [
    "ADD_ORDER_TYPE", 
    "COMPLETED_STATE", 
    "FAILED_STATE", 
    "HEADER_PROGRESS_BIG_BITMAP_FILL", 
    "HEADER_PROGRESS_BIG_BITMAP_FILL_HEIGHT", 
    "HEADER_PROGRESS_BITMAP_FILL", 
    "HEADER_PROGRESS_BITMAP_FILL_HEIGHT", 
    "HEADER_PROGRESS_BLOCK_COMPLETED", 
    "HEADER_PROGRESS_BLOCK_FAILED", 
    "HEADER_PROGRESS_BLOCK_IN_PROGRESS", 
    "HEADER_PROGRESS_BLOCK_NOT_STARTED", 
    "HEADER_PROGRESS_LINKAGE_BIATHLON", 
    "HEADER_PROGRESS_LINKAGE_BIG_BIATHLON", 
    "HEADER_PROGRESS_LINKAGE_BIG_COUNTER", 
    "HEADER_PROGRESS_LINKAGE_BIG_SERIES", 
    "HEADER_PROGRESS_LINKAGE_COUNTER", 
    "HEADER_PROGRESS_LINKAGE_LIMITED", 
    "HEADER_PROGRESS_LINKAGE_NONE", 
    "HEADER_PROGRESS_LINKAGE_SERIES", 
    "HEADER_PROGRESS_LINKAGE_SIMPLE", 
    "HEADER_PROGRESS_TYPE_BIATHLON", 
    "HEADER_PROGRESS_TYPE_COUNTER", 
    "HEADER_PROGRESS_TYPE_LIMITED", 
    "HEADER_PROGRESS_TYPE_NONE", 
    "HEADER_PROGRESS_TYPE_SERIES", 
    "HEADER_PROGRESS_TYPE_SIMPLE", 
    "ICON_CONDITION_SIZE_128_DECOR", 
    "ICON_CONDITION_SIZE_90", 
    "IN_PROGRESS_STATE", 
    "MAIN_ORDER_TYPE", 
    "NOT_STARTED_STATE", 
    "ORDER_TYPES", 
    "PRELIMINARY_FAILED_STATE", 
    "PROGRESS_DASHED_BIG_DASH", 
    "PROGRESS_DASHED_BIG_DASH_ICON", 
    "PROGRESS_DASHED_DASH", 
    "PROGRESS_DASHED_DASH_ICON", 
    "PROGRESS_DASHED_DASH_STATE_CURRENT", 
    "PROGRESS_DASHED_DASH_STATE_EMPTY", 
    "PROGRESS_DASHED_DASH_STATE_FAILED", 
    "PROGRESS_DASHED_DASH_STATE_SUCCESS", 
    "PROGRESS_SCOPE_BATTLE", 
    "PROGRESS_SCOPE_HANGAR", 
    "PROGRESS_SOLID_BIG_SEPARATOR_CMPNT", 
    "PROGRESS_SOLID_POINT_STATE_CURRENT", 
    "PROGRESS_SOLID_POINT_STATE_NEXT", 
    "PROGRESS_SOLID_POINT_STATE_PREV", 
    "PROGRESS_SOLID_SEPARATOR_CMPNT", 
    "QP_METRIC_LIMITER_CMP_TAB", 
    "QP_METRIC_LIMITER_CMP_TOP", 
    "QP_METRIC_RANGE_VALUES_CMP_TAB", 
    "QP_METRIC_RANGE_VALUES_CMP_TOP", 
    "QP_METRIC_SIMPLE_CMP_TAB", 
    "QP_METRIC_SIMPLE_CMP_TOP", 
    "QP_METRIC_SIMPLE_VALUE_CMP_TAB", 
    "QP_METRIC_SIMPLE_VALUE_CMP_TOP", 
    "QP_METRIC_TIMER_CMP_TAB", 
    "QP_METRIC_TIMER_CMP_TOP", 
    "QP_METRIC_TYPE_LIMITER", 
    "QP_METRIC_TYPE_RANGE", 
    "QP_METRIC_TYPE_SIMPLE", 
    "QP_METRIC_TYPE_SIMPLE_VALUE", 
    "QP_METRIC_TYPE_TIMER", 
    "QP_METRIC_TYPE_VEHICLES", 
    "QP_METRIC_VEHICLES_CMP_TAB", 
    "QP_METRIC_VEHICLES_CMP_TOP", 
    "QP_OR_CONDITION_ICON_AWARD", 
    "QP_OR_CONDITION_ICON_TAB", 
    "QP_OR_CONDITION_ICON_TOP", 
    "QP_TAB_ALERT_LABEL", 
    "QP_TEXT_COLOR_STATE_COMPLETED", 
    "QP_TEXT_COLOR_STATE_COMPLETED_VALUE", 
    "QP_TEXT_COLOR_STATE_FAILD", 
    "QP_TEXT_COLOR_STATE_FAILD_VALUE", 
    "QP_TEXT_COLOR_STATE_IN_PROGRESS", 
    "QP_TEXT_COLOR_STATE_IN_PROGRESS_VALUE", 
    "QP_TIMER_STATE_CRITICAL", 
    "QP_TIMER_STATE_NORMAL", 
    "QP_TIMER_STATE_WARNING", 
    "QP_TIMER_STATE_WAS_COMPLETED", 
    "QP_VIEW_RENDERER_CONDITION_AWARD", 
    "QP_VIEW_RENDERER_QUEST_AWARD", 
    "QP_VIEW_RENDERER_TAB", 
    "QP_VIEW_RENDERER_TOP", 
    "QUEST_PROGRESS_BAR_HEXAGON_100", 
    "QUEST_PROGRESS_BAR_HEXAGON_40", 
    "QUEST_PROGRESS_BAR_HEXAGON_94", 
    "QUEST_PROGRESS_BAR_RADIAL_100", 
    "QUEST_PROGRESS_BAR_RADIAL_42", 
    "QUEST_PROGRESS_BAR_RADIAL_54", 
    "QUEST_PROGRESS_BAR_RHOMBUS_42", 
    "QUEST_PROGRESS_BAR_RHOMBUS_58", 
    "QUEST_PROGRESS_BAR_TYPE_CUMULATIVE", 
    "QUEST_PROGRESS_BAR_TYPE_REGULARE", 
    "QUEST_PROGRESS_METRICS_SKIP_TAB", 
    "QUEST_PROGRESS_STATES", 
    "VIEW_TYPES", 
    "VIEW_TYPE_QUEST_AWARD", 
    "VIEW_TYPE_TAB", 
    "VIEW_TYPE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.formatters.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_STATES", 
    "FAILED", 
    "FINISHED_STATES", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "PRELIMINARY_COMPLETED", 
    "PRELIMINARY_FAILED"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.formatters.RES_ICONS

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

### gui.server_events.personal_progress.formatters.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.formatters.RES_ICONS", 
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

### gui.server_events.personal_progress.formatters.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.formatters.makeTooltip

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

### gui.server_events.personal_progress.formatters.namedtuple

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

- gui.server_events.personal_progress.formatters.BATTLE_RESULTS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.BATTLE_RESULTS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.BATTLE_RESULTS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.BATTLE_RESULTS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.BATTLE_RESULTS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.BATTLE_RESULTS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.BATTLE_RESULTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.DetailedProgressFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.DetailedProgressFormatter._makeBodyProgressData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.DetailedProgressFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.DetailedProgressFormatter.hasProgressForReset (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.DetailedProgressFormatter — INHERITS → gui.server_events.personal_progress.formatters.ProgressesFormatter (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.formatters.LobbyProgressStorage._getCurrentScope (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.formatters.LobbyProgressStorage._getMetricsVisitors (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.formatters.LobbyProgressStorage.getBodyProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.formatters.LobbyProgressStorage.getHeaderProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.formatters.LobbyProgressStorage.getUniqueCompletionRequirement (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.formatters.LobbyProgressStorage.markAsCompleted (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.LobbyProgressStorage — INHERITS → gui.server_events.personal_progress.storage.ClientProgressStorage (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS_30 — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS_30.chainNameByRole (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS_30 — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._getIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._getIterateData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._getValueData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter._makeBodyProgressData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter.getConditionsData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PMAwardScreenConditionsFormatter — INHERITS → gui.server_events.personal_progress.formatters.ProgressesFormatter (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PMCardConditionsFormatter — INHERITS → gui.server_events.personal_progress.formatters.DetailedProgressFormatter (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PMTooltipConditionsFormatters — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PMTooltipConditionsFormatters.format (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PMTooltipConditionsFormatters — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionStatusValues (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionsData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getTitleStatusValues (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packBlock (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packCondition (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packStatusText (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packTitle (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter.getConditionsData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter.getFailedDescription (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter.getMultiplierDescription (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleConditionsFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.PostBattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.formatters.PostBattleProgressStorage._getMetricsVisitors (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.PostBattleProgressStorage — INHERITS → gui.server_events.personal_progress.storage.LobbyProgressStorage (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.ProgressesFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.ProgressesFormatter._ProgressesFormatter__addDummyHeaderProgress (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.ProgressesFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.ProgressesFormatter._ProgressesFormatter__addUniqueHeaderProgress (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.ProgressesFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.ProgressesFormatter._bodyFormat (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.ProgressesFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.ProgressesFormatter._makeBodyProgressData (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.ProgressesFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.ProgressesFormatter.bodyFormat (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.ProgressesFormatter — DECLARES_METHOD → gui.server_events.personal_progress.formatters.ProgressesFormatter.headerFormat (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.ProgressesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.QUEST_PROGRESS_BASE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getResource (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — DECLARES_METHOD → gui.server_events.personal_progress.formatters.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.server_events.personal_progress.formatters.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.formatters — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.server_events.personal_progress.formatters — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.server_events.personal_progress.formatters — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.server_events.personal_progress.formatters — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:24Z | runtime_introspection | Read-only REPL inventory: 164 symbols and 160 relationships.
