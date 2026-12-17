# gui.Scaleform.daapi.view.lobby.server_events.events_helpers runtime API

- Module: gui.Scaleform.daapi.view.lobby.server_events.events_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:47Z
- Symbols: 415
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ALLIANCE_TO_NATIONS", 
    "BATTLE_MATTERS_QUEST_ID", 
    "BATTLE_PASS_RANDOM_QUEST_ID_PREFIX", 
    "BattlePassConsts", 
    "BattlePassProgress", 
    "BattleTokensBonus", 
    "EVENT_TYPE", 
    "EventInfoModel", 
    "EventPostBattleInfo", 
    "FINISH_TIME_LEFT_TO_SHOW", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "IBattlePassController", 
    "ICustomizationService", 
    "IEventsCache", 
    "IItemsCache", 
    "MAX_BONUS_LIMIT", 
    "MISSIONS_STATES", 
    "MotiveQuestPostBattleInfo", 
    "NON_CHAPTER_ID", 
    "OldStyleBonusesFormatter", 
    "PERSONAL_MISSIONS", 
    "PERSONAL_MISSIONS_ALIASES", 
    "PM_BRANCH", 
    "PersonalMissionPostBattleInfo", 
    "PostBattleConditionsFormatter", 
    "Progression2dStyleFormater", 
    "QUESTS", 
    "QUESTS_ALIASES", 
    "QuestInfoModel", 
    "QuestPostBattleInfo", 
    "R", 
    "START_TIME_LIMIT", 
    "TOOLTIPS", 
    "TYPE_CHECKING", 
    "_AWARDS_PER_PAGE", 
    "_BattleMattersQuestInfo", 
    "_BattlePassRandomQuestPostBattleInfo", 
    "_ChapterProgress", 
    "_getEventInfoData", 
    "_ms", 
    "_questBranchToTabMap", 
    "absolute_import", 
    "backport", 
    "conditions", 
    "constants", 
    "convertTokensInBonusData", 
    "defaultdict", 
    "dependency", 
    "division", 
    "first", 
    "formatters", 
    "get2dProgressionStylePostBattleInfo", 
    "getBonusDataFromOneOfBonuses", 
    "getC11n2dProgressionLinkBtnParams", 
    "getChainVehRequirements", 
    "getChainVehTypeAndLevelRestrictions", 
    "getDataByC11nQuest", 
    "getEventPostBattleInfo", 
    "getNationText", 
    "getNationsFilterAssetPath", 
    "getNationsForChain", 
    "getPostProgressionLevel", 
    "i18n", 
    "icons", 
    "int2roman", 
    "isDailyQuest", 
    "isPostProgressionChapter", 
    "makeHtmlString", 
    "namedtuple", 
    "operator", 
    "quest_settings", 
    "round_py2_style_int", 
    "text_styles", 
    "time_utils", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BATTLE_MATTERS_QUEST_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BATTLE_PASS_RANDOM_QUEST_ID_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassConsts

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_BattlePassProgress__BATTLE_PASS_POINTS", 
    "_BattlePassProgress__battlePassController", 
    "_BattlePassProgress__eventsCache", 
    "_BattlePassProgress__getRewardType", 
    "_BattlePassProgress__initExtendedData", 
    "_BattlePassProgress__isQuestCompleted", 
    "availablePoints", 
    "battlePassComplete", 
    "bonusCapPoints", 
    "bpTopExternalPoints", 
    "bpTopExternalPointsTotalAmount", 
    "bpTopPoints", 
    "currentChapterID", 
    "getCurrentLevel", 
    "getCurrentLevelPoints", 
    "getLevelAwards", 
    "getLevelAwardsByType", 
    "getMaxLevelPoints", 
    "getPointsDiff", 
    "getPreviousLevel", 
    "hasBattlePass", 
    "hasProgress", 
    "isApplied", 
    "isDone", 
    "isLevelMax", 
    "isLevelReached", 
    "pointsAux", 
    "previousChapterID", 
    "questPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__getRewardType

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__initExtendedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__isQuestCompleted

- Kind: method
- Signature: (_, previousProgress, currentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "_", 
      "previousProgress", 
      "currentProgress"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.availablePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.battlePassComplete

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bonusCapPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopExternalPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopExternalPointsTotalAmount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.currentChapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getCurrentLevel

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getCurrentLevelPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getLevelAwards

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getLevelAwardsByType

- Kind: method
- Signature: (self, chapterID, level, rewardType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level", 
      "rewardType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getMaxLevelPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getPointsDiff

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getPreviousLevel

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.hasBattlePass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.hasProgress

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isApplied

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isDone

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isLevelMax

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isLevelReached

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.pointsAux

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.previousChapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.questPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getUserName", 
    "eventsCache", 
    "formatValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus._getUserName

- Kind: method
- Signature: (self, styleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EVENT_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "timeValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_filterBonuses", 
    "_getBonusCount", 
    "_getBonuses", 
    "_getEventsByIDs", 
    "_getProgressValues", 
    "_getProgresses", 
    "getInfo", 
    "getPostBattleInfo"
  ], 
  "bases": [
    "gui.server_events.events_helpers.EventInfoModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._filterBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "bonuses"
    ], 
    "code_flags": 24651, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getEventsByIDs

- Kind: method
- Signature: (cls, ids, svrEvents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "ids", 
      "svrEvents"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgressValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "pPrev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgresses

- Kind: method
- Signature: (self, pCur, pPrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pCur", 
      "pPrev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "pPrev", 
      "noProgressInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getPostBattleInfo

- Kind: method
- Signature: (self, svrEvents, pCur, pPrev, isProgressReset, isCompleted, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "pPrev", 
      "isProgressReset", 
      "isCompleted"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.FINISH_TIME_LEFT_TO_SHOW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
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
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MAX_BONUS_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MISSIONS_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getPostBattleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo.getPostBattleInfo

- Kind: method
- Signature: (self, svrEvents, pCur, pPrev, isProgressReset, isCompleted, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "pPrev", 
      "isProgressReset", 
      "isCompleted"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.NON_CHAPTER_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getFormattedBonuses"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter.getFormattedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonuses", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/awards_formatters.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "AWARDS_1_LINKAGE", 
    "AWARDS_2_LINKAGE", 
    "AWARDS_3_LINKAGE", 
    "AWARDS_4_LINKAGE", 
    "AWARDS_CMP_LINKAGES", 
    "BADGES_1_LINKAGE", 
    "BADGES_2_LINKAGE", 
    "BADGES_3_LINKAGE", 
    "BADGES_4_LINKAGE", 
    "BADGES_5_LINKAGE", 
    "BADGES_CMP_LINKAGES", 
    "CHAIN_BTN_LINKACGE", 
    "FREE_SHEET_PM2_POPOVER", 
    "FREE_SHEET_POPOVER", 
    "OPERATION_COMPLETE_FULL_STATE", 
    "OPERATION_COMPLETE_STATE", 
    "OPERATION_CURRENT_STATE", 
    "OPERATION_DISABLED_STATE", 
    "OPERATION_LOCKED_STATE", 
    "OPERATION_MAIN_AWARD_LINKAGE", 
    "OPERATION_NO_VEHICLE_STATE", 
    "OPERATION_PAUSED_STATE", 
    "OPERATION_POSTPONED_STATE", 
    "OPERATION_STATES", 
    "OPERATION_UNLOCKED_STATE", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_1_ID", 
    "PERONAL_MISSIONS_OPERATIONS_SEASON_2_ID", 
    "PERONAL_MISSIONS_PM_TYPE_PERSONAL_MISSION_2", 
    "PERONAL_MISSIONS_PM_TYPE_REGULAR", 
    "PERSONAL_MISSIONS2_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_AWARDS_VIEW_LINKAGE", 
    "PERSONAL_MISSIONS_MAP_VIEW_ALIAS", 
    "PERSONAL_MISSIONS_OPERATIONS", 
    "PERSONAL_MISSIONS_OPERATIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_OPERATION_AWARDS_SCREEN_ALIAS", 
    "PERSONAL_MISSIONS_PAGE_ALIAS", 
    "PERSONAL_MISSIONS_PLAN_AT_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_HT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_LT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_MT_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_1_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_OPER_2_LINKAGE", 
    "PERSONAL_MISSIONS_PLAN_SPG_LINKAGE", 
    "PERSONAL_MISSIONS_QUEST_AWARD_SCREEN_ALIAS", 
    "PERSONAL_MISSION_BROWSER_VIEW_ALIAS", 
    "PERSONAL_MISSION_FIRST_ENTRY_AWARD_VIEW_ALIAS", 
    "PM_S1_PLAN_1_URL", 
    "PM_S1_PLAN_2_URL", 
    "PM_S1_PLAN_3_URL", 
    "PM_S1_PLAN_4_URL", 
    "PM_S1_PLAN_5_URL", 
    "PM_S2_PLAN_1_LINKAGE", 
    "PM_S2_PLAN_1_URL", 
    "PM_S2_PLAN_2_LINKAGE", 
    "PM_S2_PLAN_2_URL", 
    "PM_S2_PLAN_3_LINKAGE", 
    "PM_S2_PLAN_3_URL", 
    "PM_S2_PLAN_4_LINKAGE", 
    "PM_S2_PLAN_4_URL", 
    "POST_BATTLE_STATE_DONE", 
    "POST_BATTLE_STATE_FAILED", 
    "POST_BATTLE_STATE_FULL_DONE", 
    "POST_BATTLE_STATE_IN_PROGRESS", 
    "POST_BATTLE_STATE_NONE", 
    "REGION_COMPLETED", 
    "REGION_DISABLED", 
    "REGION_FULLY_COMPLETED", 
    "REGION_IN_PROGRESS", 
    "REGION_NOT_AVAILABLE", 
    "REGION_NOT_COMPLETED", 
    "REGION_ON_PAUSE", 
    "REGION_STATES", 
    "TANK_GIRLS_POPOVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PM_BRANCH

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getStatus", 
    "getPostBattleInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pCur", 
      "pmComplete", 
      "failed"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo.getPostBattleInfo

- Kind: method
- Signature: (self, svrEvents, pCur, pPrev, isProgressReset, isCompleted, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "pPrev", 
      "isProgressReset", 
      "isCompleted"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionStatusValues

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionsData

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getTitleStatusValues

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packBlock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packCondition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packStatusText

- Kind: method
- Signature: (self, statusConditionValues)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packTitle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getConditionsData

- Kind: method
- Signature: (self, isMain)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getFailedDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getMultiplierDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "c11nService", 
    "getProgress", 
    "getProgressRate", 
    "getStatus", 
    "getTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgress

- Kind: method
- Signature: (cls, event, pCur, pPrev, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "event", 
      "pCur", 
      "pPrev", 
      "isCompleted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgressRate

- Kind: method
- Signature: (cls, event, pCur, pPrev, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "event", 
      "pCur", 
      "pPrev", 
      "isCompleted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isComplete"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "style"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1726, 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "alliance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "battleTypeName", 
      "keyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getActiveDateTimeString", 
    "_getCompleteDailyStatus", 
    "_getCompleteKey", 
    "_getCompleteWeeklyKey", 
    "_getCompleteWeeklyStatus", 
    "_getDailyResetStatus", 
    "_getWeeklyResetStatus", 
    "getTimerMsg"
  ], 
  "bases": [
    "gui.server_events.events_helpers.EventInfoModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteDailyStatus

- Kind: method
- Signature: (self, completeKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completeKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyStatus

- Kind: method
- Signature: (self, completeKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completeKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getDailyResetStatus

- Kind: method
- Signature: (self, resetLabelKey, labeFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resetLabelKey", 
      "labeFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getWeeklyResetStatus

- Kind: method
- Signature: (self, resetLabelKey, labeFormatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "resetLabelKey", 
      "labeFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [
      "comeToEndInMinutes"
    ], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESS_TOOLTIP_MAX_ITEMS", 
    "_getBonusCount", 
    "_getBonuses", 
    "_getProgressValues", 
    "_getStatus", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo", 
    "gui.server_events.events_helpers.QuestInfoModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonusCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "bonuses"
    ], 
    "code_flags": 24651, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getProgressValues

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "pPrev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pCur"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.START_TIME_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4802, 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "key1"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "btnType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "rentType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "key0", 
      "part"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/TOOLTIPS.py", 
    "first_line": 7223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._AWARDS_PER_PAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getProgresses", 
    "getInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo._getProgresses

- Kind: method
- Signature: (self, pCur, pPrev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pCur", 
      "pPrev"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo.getInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "svrEvents", 
      "pCur", 
      "pPrev", 
      "noProgressInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_filterBonuses"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo._filterBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ChapterProgress(previousPoints, currentPoints, previousLevel, currentLevel, currentLevelPoints, maxLevelPoints)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentLevel", 
    "currentLevelPoints", 
    "currentPoints", 
    "maxLevelPoints", 
    "previousLevel", 
    "previousPoints"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ChapterProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ChapterProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress", 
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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevelPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.maxLevelPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress"
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._getEventInfoData

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.convertTokensInBonusData

- Kind: function
- Signature: (event, bonusData, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "event", 
      "bonusData", 
      "questTokensConvertion", 
      "questTokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/token_converter_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.first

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.get2dProgressionStylePostBattleInfo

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getBonusDataFromOneOfBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "pCur"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/token_converter_helper.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getC11n2dProgressionLinkBtnParams

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/progression_helpers.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getChainVehRequirements

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "operation", 
      "chainID", 
      "useIcons"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getChainVehTypeAndLevelRestrictions

- Kind: function
- Signature: (operation, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "operation", 
      "chainID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getDataByC11nQuest

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getEventPostBattleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "event", 
      "svrEvents", 
      "pCur", 
      "pPrev", 
      "isProgressReset", 
      "isCompleted"
    ], 
    "code_flags": 24651, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getNationText

- Kind: function
- Signature: (nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/formaters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getNationsFilterAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationName", 
      "extension"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ".png"
    ], 
    "filename": "scripts/client/gui/Scaleform/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getNationsForChain

- Kind: function
- Signature: (operation, chainID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "operation", 
      "chainID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/events_helpers.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.getPostProgressionLevel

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.isDailyQuest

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
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.isPostProgressionChapter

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.makeHtmlString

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.namedtuple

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.viewitems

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

### gui.Scaleform.daapi.view.lobby.server_events.events_helpers.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__getRewardType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__initExtendedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress._BattlePassProgress__isQuestCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getCurrentLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getLevelAwards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getLevelAwardsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getMaxLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getPointsDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.getPreviousLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.hasProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isDone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isLevelMax (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isLevelReached (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.availablePoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.battlePassComplete (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bonusCapPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopExternalPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopExternalPointsTotalAmount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.bpTopPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.currentChapterID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.hasBattlePass (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.isApplied (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.pointsAux (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.previousChapterID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress.questPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattlePassProgress — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus._getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.formatValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.BattleTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._filterBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonusCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getEventsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgressValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo._getProgresses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo.getPostBattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo — INHERITS → gui.server_events.events_helpers.EventInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MISSIONS_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo.getPostBattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.MotiveQuestPostBattleInfo — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter.getFormattedBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.OldStyleBonusesFormatter — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo._getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo.getPostBattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PersonalMissionPostBattleInfo — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionStatusValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getPureConditionsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__getTitleStatusValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packCondition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packStatusText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter._PostBattleConditionsFormatter__packTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getConditionsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getFailedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter.getMultiplierDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.PostBattleConditionsFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getProgressRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.Progression2dStyleFormater — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteDailyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getCompleteWeeklyStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getDailyResetStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel._getWeeklyResetStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel.getTimerMsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestInfoModel — INHERITS → gui.server_events.events_helpers.EventInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonusCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getProgressValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo._getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.EventPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo — INHERITS → gui.server_events.events_helpers.QuestInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo._getProgresses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo.getInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattleMattersQuestInfo — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo._filterBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._BattlePassRandomQuestPostBattleInfo — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.events_helpers.QuestPostBattleInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentLevelPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.currentPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.maxLevelPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress.previousPoints (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers._ChapterProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.server_events.events_helpers — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:47Z | runtime_introspection | Read-only REPL inventory: 415 symbols and 394 relationships.
