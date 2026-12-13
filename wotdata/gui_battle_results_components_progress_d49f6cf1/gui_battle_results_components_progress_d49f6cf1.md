# gui.battle_results.components.progress runtime API

- Module: gui.battle_results.components.progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:33Z
- Symbols: 363
- Resources: 0

## Runtime symbols

### gui.battle_results.components.progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "BattlePassConsts", 
    "BattlePassProgressBlock", 
    "BattlePassTextBonusesPacker", 
    "DogTagsProgressBlock", 
    "EVENT_TYPE", 
    "IBattlePassController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "MIN_BATTLES_TO_SHOW_PROGRESS", 
    "MISSIONS_STATES", 
    "PMComplete", 
    "PROGRESS_ACTION", 
    "PrestigeProgress", 
    "PrestigeProgressVO", 
    "ProgressiveCustomizationVO", 
    "ProgressiveRewardVO", 
    "QUESTS_ALIASES", 
    "QuestProgressiveCustomizationVO", 
    "QuestsBonusComposer", 
    "QuestsProgressBlock", 
    "R", 
    "TOOLTIPS", 
    "Tankman", 
    "VehicleProgressBlock", 
    "VehicleProgressHelper", 
    "_POST_BATTLE_RES", 
    "_logger", 
    "_makeTankmanDescription", 
    "_makeTankmanVO", 
    "_makeUnlockModuleVO", 
    "_makeUnlockVehicleVO", 
    "_makeVehicleDescription", 
    "_ms", 
    "backport", 
    "base", 
    "battleMattersProgressFilter", 
    "chain", 
    "deepcopy", 
    "dependency", 
    "dogTagComposer", 
    "formatters", 
    "get2dProgressionStylePostBattleInfo", 
    "getC11n2dProgressionLinkBtnParams", 
    "getC11nProgressionLinkBtnParams", 
    "getDataByC11nQuest", 
    "getDogTagsProgress", 
    "getEventPostBattleInfo", 
    "getItemUnlockPricesVO", 
    "getLevelIconPath", 
    "getPrestigeProgress", 
    "getProgressiveCustomizationProgress", 
    "getProgressiveRewardVO", 
    "isC11nQuest", 
    "isPostProgressionChapter", 
    "isQuestCompleted", 
    "localizedFullName", 
    "logging", 
    "namedtuple", 
    "operator", 
    "packQuestProgressData", 
    "parseEventID", 
    "pm", 
    "prConst", 
    "text_styles", 
    "typing"
  ]
}

### gui.battle_results.components.progress.BATTLE_RESULTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 529, 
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

### gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsCalculation

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

### gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsTimeLbl

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

### gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipBody

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

### gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

### gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsLabel

- Kind: method
- Signature: (cls, statName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

### gui.battle_results.components.progress.BATTLE_RESULTS.getVehicleDeadState

- Kind: method
- Signature: (cls, intType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

### gui.battle_results.components.progress.BattlePassConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.battle_results.components.progress.BattlePassProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattlePassProgressBlock__battlePass", 
    "_BattlePassProgressBlock__formatBattlePassPoints", 
    "_BattlePassProgressBlock__formatBattlePassProgress", 
    "_BattlePassProgressBlock__getChapterName", 
    "_BattlePassProgressBlock__getMissionState", 
    "_BattlePassProgressBlock__getPointsInfo", 
    "_BattlePassProgressBlock__getProgressBarType", 
    "_BattlePassProgressBlock__makePointsInfo", 
    "_BattlePassProgressBlock__makePointsList", 
    "_BattlePassProgressBlock__makeProgressAwards", 
    "_BattlePassProgressBlock__makeProgressList", 
    "_BattlePassProgressBlock__makeProgressQuestInfo", 
    "_getDescription", 
    "_getProgressDiffTooltip", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassPoints

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress

- Kind: method
- Signature: (cls, progress, level, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName

- Kind: method
- Signature: (cls, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState

- Kind: method
- Signature: (isDone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo

- Kind: method
- Signature: (description, tooltip, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType

- Kind: method
- Signature: (needShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards

- Kind: method
- Signature: (progress, chapter, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList

- Kind: method
- Signature: (cls, progress, chapter, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo

- Kind: method
- Signature: (cls, progress, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._getDescription

- Kind: method
- Signature: (progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip

- Kind: method
- Signature: (progress, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassProgressBlock"
}

### gui.battle_results.components.progress.BattlePassTextBonusesPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardsPacker"
  ]
}

### gui.battle_results.components.progress.BattlePassTextBonusesPacker._getBonusFormatter

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassTextBonusesPacker"
}

### gui.battle_results.components.progress.BattlePassTextBonusesPacker.format

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.BattlePassTextBonusesPacker"
}

### gui.battle_results.components.progress.DogTagsProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DogTagsProgressBlock__getInfoDescription", 
    "_DogTagsProgressBlock__getInfoTitle", 
    "_formatDogTag", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoDescription

- Kind: method
- Signature: (dogTagProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

### gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoTitle

- Kind: method
- Signature: (dogTagProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

### gui.battle_results.components.progress.DogTagsProgressBlock._formatDogTag

- Kind: method
- Signature: (cls, dogTagProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

### gui.battle_results.components.progress.DogTagsProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

### gui.battle_results.components.progress.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

### gui.battle_results.components.progress.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_results.components.progress.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

### gui.battle_results.components.progress.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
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

### gui.battle_results.components.progress.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

### gui.battle_results.components.progress.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.battle_results.components.progress.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

### gui.battle_results.components.progress.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

### gui.battle_results.components.progress.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

### gui.battle_results.components.progress.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

### gui.battle_results.components.progress.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

### gui.battle_results.components.progress.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

### gui.battle_results.components.progress.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

### gui.battle_results.components.progress.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.battle_results.components.progress.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

### gui.battle_results.components.progress.MIN_BATTLES_TO_SHOW_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.components.progress.MISSIONS_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.progress.PMComplete

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PMComplete(isMainComplete, isAddComplete)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isAddComplete", 
    "isMainComplete"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.progress.PMComplete._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

### gui.battle_results.components.progress.PMComplete._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PMComplete object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

### gui.battle_results.components.progress.PMComplete._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PMComplete object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

### gui.battle_results.components.progress.PMComplete.isAddComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

### gui.battle_results.components.progress.PMComplete.isMainComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

### gui.battle_results.components.progress.PROGRESS_ACTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "NEW_FREE_SKILL_UNLOCK_TYPE", 
    "NEW_SKILL_UNLOCK_TYPE", 
    "PURCHASE_UNLOCK_TYPE", 
    "RESEARCH_UNLOCK_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.progress.PrestigeProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrestigeProgress(vehCD, oldGradeType, currentGradeType, oldGrade, currentGrade, oldLvl, newLvl, currentXP, currentNextLvlXP, oldXP, oldNextLvlXP, gainedXP)

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentGrade", 
    "currentGradeType", 
    "currentNextLvlXP", 
    "currentXP", 
    "gainedXP", 
    "newLvl", 
    "oldGrade", 
    "oldGradeType", 
    "oldLvl", 
    "oldNextLvlXP", 
    "oldXP", 
    "vehCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.components.progress.PrestigeProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrestigeProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrestigeProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.currentGrade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.currentGradeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.currentNextLvlXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.currentXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.gainedXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.newLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.oldGrade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.oldGradeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.oldLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.oldNextLvlXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.oldXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgress.vehCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

### gui.battle_results.components.progress.PrestigeProgressVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrestigeProgressVO__createPrestigeVO", 
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.progress.PrestigeProgressVO._PrestigeProgressVO__createPrestigeVO

- Kind: method
- Signature: (prestigeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgressVO"
}

### gui.battle_results.components.progress.PrestigeProgressVO._convert

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgressVO"
}

### gui.battle_results.components.progress.ProgressiveCustomizationVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_itemsCache", 
    "getVO"
  ], 
  "bases": [
    "gui.battle_results.components.base.DirectStatsItem"
  ]
}

### gui.battle_results.components.progress.ProgressiveCustomizationVO.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ProgressiveCustomizationVO"
}

### gui.battle_results.components.progress.ProgressiveRewardVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "eventsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

### gui.battle_results.components.progress.ProgressiveRewardVO._convert

- Kind: method
- Signature: (self, record, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.ProgressiveRewardVO"
}

### gui.battle_results.components.progress.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.progress.QuestProgressiveCustomizationVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_itemsCache", 
    "getVO"
  ], 
  "bases": [
    "gui.battle_results.components.base.DirectStatsItem"
  ]
}

### gui.battle_results.components.progress.QuestProgressiveCustomizationVO.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestProgressiveCustomizationVO"
}

### gui.battle_results.components.progress.QuestsBonusComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_packBonus", 
    "_packBonuses", 
    "addFormatter", 
    "getFormattedBonuses", 
    "getPreformattedBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.progress.QuestsBonusComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

### gui.battle_results.components.progress.QuestsBonusComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

### gui.battle_results.components.progress.QuestsBonusComposer.addFormatter

- Kind: method
- Signature: (self, formatters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

### gui.battle_results.components.progress.QuestsBonusComposer.getFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

### gui.battle_results.components.progress.QuestsBonusComposer.getPreformattedBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

### gui.battle_results.components.progress.QuestsProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_QuestsProgressBlock__eventsCache", 
    "_QuestsProgressBlock__sortCommonQuestsFunc", 
    "_QuestsProgressBlock__sortPersonalMissions", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc

- Kind: method
- Signature: (aData, bData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

### gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

### gui.battle_results.components.progress.QuestsProgressBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

### gui.battle_results.components.progress.QuestsProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

### gui.battle_results.components.progress.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.battle_results.components.progress.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.VehicleProgressBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_itemsCache", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### gui.battle_results.components.progress.VehicleProgressBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressBlock"
}

### gui.battle_results.components.progress.VehicleProgressBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressBlock"
}

### gui.battle_results.components.progress.VehicleProgressHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleProgressHelper__avgVehicleXp", 
    "_VehicleProgressHelper__getAvgBattles2NewSkill", 
    "_VehicleProgressHelper__getAvgBattles2Unlock", 
    "_VehicleProgressHelper__getBonusSkillsAmount", 
    "_VehicleProgressHelper__unlocks", 
    "_VehicleProgressHelper__vehTypeCompDescr", 
    "_VehicleProgressHelper__vehicle", 
    "_VehicleProgressHelper__vehicleXp", 
    "_getAvgVehicleXp", 
    "_itemsCache", 
    "_lobbyContext", 
    "clear", 
    "getNewSkilledTankmen", 
    "getReady2UnlockItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill

- Kind: method
- Signature: (self, avgTmanXp, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

### gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock

- Kind: method
- Signature: (self, unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

### gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount

- Kind: method
- Signature: (tmanToCheck, skillsCountBefore, skillsCountAfter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

### gui.battle_results.components.progress.VehicleProgressHelper._getAvgVehicleXp

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

### gui.battle_results.components.progress.VehicleProgressHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

### gui.battle_results.components.progress.VehicleProgressHelper.getNewSkilledTankmen

- Kind: method
- Signature: (self, tankmenXps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

### gui.battle_results.components.progress.VehicleProgressHelper.getReady2UnlockItems

- Kind: method
- Signature: (self, vehicleBattleXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

### gui.battle_results.components.progress._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_results.components.progress._makeTankmanDescription

- Kind: function
- Signature: (roleName, fullName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress._makeTankmanVO

- Kind: function
- Signature: (tman, newSkillEarned, bonusSkillsAmount, avgBattles2NewSkill, skinItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress._makeUnlockModuleVO

- Kind: function
- Signature: (item, unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress._makeUnlockVehicleVO

- Kind: function
- Signature: (item, unlockProps, avgBattlesTillUnlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress._makeVehicleDescription

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.battleMattersProgressFilter

- Kind: function
- Signature: (reusable, allCommonQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.components.progress.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.dogTagComposer

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.dog_tag_composer.DogTagComposerClient"
}

### gui.battle_results.components.progress.get2dProgressionStylePostBattleInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getC11n2dProgressionLinkBtnParams

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getC11nProgressionLinkBtnParams

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getDataByC11nQuest

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getDogTagsProgress

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getEventPostBattleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getItemUnlockPricesVO

- Kind: function
- Signature: (*unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getLevelIconPath

- Kind: function
- Signature: (vehLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getPrestigeProgress

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getProgressiveCustomizationProgress

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.getProgressiveRewardVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.isC11nQuest

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.isPostProgressionChapter

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.isQuestCompleted

- Kind: function
- Signature: (_, pPrev, pCur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.localizedFullName

- Kind: function
- Signature: (crewSkin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.packQuestProgressData

- Kind: function
- Signature: (qID, allCommonQuests, qProgress, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.parseEventID

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.components.progress.prConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "REWARD_TYPES", 
    "REWARD_TYPE_BIG", 
    "REWARD_TYPE_BIG_HIDDEN", 
    "REWARD_TYPE_SMALL", 
    "REWARD_TYPE_SMALL_HIDDEN", 
    "STATES", 
    "STATE_NOT_RECEIVED", 
    "STATE_OPENED", 
    "STATE_PROB_MAX", 
    "STATE_PROB_MED", 
    "STATE_PROB_MIN", 
    "STATE_RECEIVED", 
    "WIDGET_LAYOUT", 
    "WIDGET_LAYOUT_H", 
    "WIDGET_LAYOUT_V"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.components.progress.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS — DECLARES_METHOD → gui.battle_results.components.progress.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassPoints (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._getDescription (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.BattlePassTextBonusesPacker — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassTextBonusesPacker._getBonusFormatter (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassTextBonusesPacker — DECLARES_METHOD → gui.battle_results.components.progress.BattlePassTextBonusesPacker.format (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassTextBonusesPacker — INHERITS → gui.server_events.awards_formatters.AwardsPacker (Runtime class __bases__)
- gui.battle_results.components.progress.DogTagsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoDescription (Runtime class dictionary)
- gui.battle_results.components.progress.DogTagsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoTitle (Runtime class dictionary)
- gui.battle_results.components.progress.DogTagsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.DogTagsProgressBlock._formatDogTag (Runtime class dictionary)
- gui.battle_results.components.progress.DogTagsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.DogTagsProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress.DogTagsProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — DECLARES_METHOD → gui.battle_results.components.progress.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.clear (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.fini (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.init (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.start (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.stop (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_METHOD → gui.battle_results.components.progress.IEventsCache.update (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.IItemsCache — DECLARES_METHOD → gui.battle_results.components.progress.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.components.progress.IItemsCache — DECLARES_METHOD → gui.battle_results.components.progress.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.components.progress.IItemsCache — DECLARES_METHOD → gui.battle_results.components.progress.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.components.progress.IItemsCache — DECLARES_METHOD → gui.battle_results.components.progress.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.components.progress.IItemsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.components.progress.IItemsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.components.progress.IItemsCache — DECLARES_PROPERTY → gui.battle_results.components.progress.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.components.progress.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_METHOD → gui.battle_results.components.progress.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.components.progress.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.components.progress.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.components.progress.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.components.progress.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.MISSIONS_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.PMComplete — DECLARES_METHOD → gui.battle_results.components.progress.PMComplete._asdict (Runtime class dictionary)
- gui.battle_results.components.progress.PMComplete — DECLARES_METHOD → gui.battle_results.components.progress.PMComplete._make (Runtime class dictionary)
- gui.battle_results.components.progress.PMComplete — DECLARES_METHOD → gui.battle_results.components.progress.PMComplete._replace (Runtime class dictionary)
- gui.battle_results.components.progress.PMComplete — DECLARES_PROPERTY → gui.battle_results.components.progress.PMComplete.isAddComplete (Runtime property descriptor)
- gui.battle_results.components.progress.PMComplete — DECLARES_PROPERTY → gui.battle_results.components.progress.PMComplete.isMainComplete (Runtime property descriptor)
- gui.battle_results.components.progress.PMComplete — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.progress.PROGRESS_ACTION — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.PrestigeProgressVO — DECLARES_METHOD → gui.battle_results.components.progress.PrestigeProgressVO._PrestigeProgressVO__createPrestigeVO (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgressVO — DECLARES_METHOD → gui.battle_results.components.progress.PrestigeProgressVO._convert (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgressVO — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_METHOD → gui.battle_results.components.progress.PrestigeProgress._asdict (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_METHOD → gui.battle_results.components.progress.PrestigeProgress._make (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_METHOD → gui.battle_results.components.progress.PrestigeProgress._replace (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.currentGrade (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.currentGradeType (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.currentNextLvlXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.currentXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.gainedXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.newLvl (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.oldGrade (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.oldGradeType (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.oldLvl (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.oldNextLvlXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.oldXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.components.progress.PrestigeProgress.vehCD (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.progress.ProgressiveCustomizationVO — DECLARES_METHOD → gui.battle_results.components.progress.ProgressiveCustomizationVO.getVO (Runtime class dictionary)
- gui.battle_results.components.progress.ProgressiveCustomizationVO — INHERITS → gui.battle_results.components.base.DirectStatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.ProgressiveRewardVO — DECLARES_METHOD → gui.battle_results.components.progress.ProgressiveRewardVO._convert (Runtime class dictionary)
- gui.battle_results.components.progress.ProgressiveRewardVO — INHERITS → gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.QuestProgressiveCustomizationVO — DECLARES_METHOD → gui.battle_results.components.progress.QuestProgressiveCustomizationVO.getVO (Runtime class dictionary)
- gui.battle_results.components.progress.QuestProgressiveCustomizationVO — INHERITS → gui.battle_results.components.base.DirectStatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.QuestsBonusComposer — DECLARES_METHOD → gui.battle_results.components.progress.QuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer — DECLARES_METHOD → gui.battle_results.components.progress.QuestsBonusComposer._packBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer — DECLARES_METHOD → gui.battle_results.components.progress.QuestsBonusComposer.addFormatter (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer — DECLARES_METHOD → gui.battle_results.components.progress.QuestsBonusComposer.getFormattedBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer — DECLARES_METHOD → gui.battle_results.components.progress.QuestsBonusComposer.getPreformattedBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.QuestsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.QuestsProgressBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.QuestsProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.level (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — DECLARES_METHOD → gui.battle_results.components.progress.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.VehicleProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressBlock — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressHelper.clear (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressHelper.getNewSkilledTankmen (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.components.progress.VehicleProgressHelper.getReady2UnlockItems (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.prConst — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.components.progress — EXPOSES_RUNTIME_INSTANCE → gui.dog_tag_composer.DogTagComposerClient (Instance found in module global namespace)
- gui.battle_results.components.progress — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → operator (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → personal_missions (Runtime module namespace reference)
- gui.battle_results.components.progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:40Z | runtime_introspection | Read-only REPL inventory: 363 symbols and 344 relationships.
