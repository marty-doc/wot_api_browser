# gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view runtime API

- Module: gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:41Z
- Symbols: 313
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "Array", 
    "BattlePassConsts", 
    "BattlePassInProgressTooltipView", 
    "BattlePassInProgressTooltipViewModel", 
    "ChapterType", 
    "IBattlePassController", 
    "IBattleRoyaleController", 
    "ILobbyContext", 
    "OrderedDict", 
    "R", 
    "RewardPointsByPlaceModel", 
    "RewardPointsModel", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "extractMinValueFromRange", 
    "g_prbLoader", 
    "getChapterType", 
    "getFormattedTimeLeft", 
    "getMergedWotPlusPointsList", 
    "getPreQueueName", 
    "getSupportedCurrentArenaBonusType", 
    "getWotPlusBattlePassTier", 
    "getWotPlusPerBattlePoints", 
    "isPostProgressionChapter", 
    "isSeasonEndingSoon", 
    "isValidWotPlusTier", 
    "packBonusModelAndTooltipData"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ARENA_BONUS_TYPE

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassConsts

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattlePassInProgressTooltipView__battlePass", 
    "_BattlePassInProgressTooltipView__battleRoyaleController", 
    "_BattlePassInProgressTooltipView__battleType", 
    "_BattlePassInProgressTooltipView__createBattleRoyalePointsBlock", 
    "_BattlePassInProgressTooltipView__getAwards", 
    "_BattlePassInProgressTooltipView__getBattleRoyalePoints", 
    "_BattlePassInProgressTooltipView__lobbyContext", 
    "_BattlePassInProgressTooltipView__updateBattleRoyalePoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon", 
    "_hasRewardPoints", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock

- Kind: method
- Signature: (self, pointsByMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointsByMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards

- Kind: method
- Signature: (self, chapterID, rewardsList, level, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterID", 
      "rewardsList", 
      "level", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints

- Kind: method
- Signature: (self, gameMode, externapPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "externapPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints

- Kind: method
- Signature: (self, model, availableBPTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "availableBPTier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._customBattleTypeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._hasRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_initialize", 
    "battleRoyaleRewardPoints", 
    "getBattleRoyaleRewardPointsType", 
    "getBattleType", 
    "getChapter", 
    "getChapterType", 
    "getCurrentPoints", 
    "getCustomBattleTypeIcon", 
    "getExpireTime", 
    "getIsBattlePassPurchased", 
    "getIsWotPlusShown", 
    "getLevel", 
    "getMaxPoints", 
    "getNotChosenRewardCount", 
    "getRewardPointsType", 
    "getRewardsCommonType", 
    "getRewardsEliteType", 
    "getTimeTillEnd", 
    "rewardPoints", 
    "rewardsCommon", 
    "rewardsElite", 
    "setBattleType", 
    "setChapter", 
    "setChapterType", 
    "setCurrentPoints", 
    "setCustomBattleTypeIcon", 
    "setExpireTime", 
    "setIsBattlePassPurchased", 
    "setIsWotPlusShown", 
    "setLevel", 
    "setMaxPoints", 
    "setNotChosenRewardCount", 
    "setTimeTillEnd"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.battleRoyaleRewardPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleRoyaleRewardPointsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCurrentPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCustomBattleTypeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsBattlePassPurchased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsWotPlusShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getMaxPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardPointsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsCommonType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsEliteType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getTimeTillEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsCommon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapterType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCurrentPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCustomBattleTypeIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setExpireTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsBattlePassPurchased

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsWotPlusShown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setMaxPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setNotChosenRewardCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setTimeTillEnd

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMON", 
    "EXTRA", 
    "HOLIDAY", 
    "POST_PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getExternalPoints", 
    "getPlace", 
    "getPoints", 
    "setExternalPoints", 
    "setPlace", 
    "setPoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getExternalPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPlace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setExternalPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPlace

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_by_place_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getExternalPointsLose", 
    "getExternalPointsWin", 
    "getIsSpecial", 
    "getPointsLose", 
    "getPointsWin", 
    "getTopCount", 
    "setExternalPointsLose", 
    "setExternalPointsWin", 
    "setIsSpecial", 
    "setPointsLose", 
    "setPointsWin", 
    "setTopCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getIsSpecial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsLose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getTopCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsLose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsWin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setIsSpecial

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsLose

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsWin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setTopCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/battle_pass/tooltips/reward_points_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.extractMinValueFromRange

- Kind: function
- Signature: (fromIndex, toIndex, targetList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "fromIndex", 
      "toIndex", 
      "targetList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_wot_plus.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getChapterType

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getFormattedTimeLeft

- Kind: function
- Signature: (seconds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seconds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getMergedWotPlusPointsList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tierID", 
      "bonusType", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_wot_plus.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getPreQueueName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "queueType", 
      "lowercase"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/formatters/invites.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getSupportedCurrentArenaBonusType

- Kind: function
- Signature: (queueType=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "queueType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getWotPlusBattlePassTier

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.getWotPlusPerBattlePoints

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.isPostProgressionChapter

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.isSeasonEndingSoon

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
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.isValidWotPlusTier

- Kind: function
- Signature: (tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tierID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_wot_plus.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_packers.py", 
    "first_line": 87, 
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

- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.addViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.getValue (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.invalidate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.remove (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.removeValues (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.reserve (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setArray (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setBool (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setMap (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setNumber (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setReal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setResource (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setString (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.setViewModel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array.transaction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleRoyaleRewardPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getChapterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getCustomBattleTypeIcon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getMaxPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardPointsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsCommonType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getRewardsEliteType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.getTimeTillEnd (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setChapterType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCurrentPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setCustomBattleTypeIcon (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setExpireTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsBattlePassPurchased (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setIsWotPlusShown (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setMaxPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.setTimeTillEnd (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.battleRoyaleRewardPoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardPoints (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsCommon (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel.rewardsElite (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._hasRewardPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.BattlePassInProgressTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ChapterType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPlace (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.getPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setExternalPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPlace (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel.setPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsByPlaceModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.getTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setExternalPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setIsSpecial (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsLose (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setPointsWin (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel.setTopCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.RewardPointsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_in_progress_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:41Z | runtime_introspection | Read-only REPL inventory: 313 symbols and 305 relationships.
