# gui.battle_pass.state_machine.states runtime API

- Module: gui.battle_pass.state_machine.states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:02Z
- Symbols: 221
- Resources: 0

## Runtime symbols

### gui.battle_pass.state_machine.states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BattlePassRewardReason", 
    "BattlePassRewardStateID", 
    "CONST_CONTAINER", 
    "ChoiceItemState", 
    "ChoiceState", 
    "ConditionTransition", 
    "EVENT_BUS_SCOPE", 
    "IBattlePassController", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "LobbySimpleEvent", 
    "LobbyState", 
    "PreviewState", 
    "R", 
    "RewardAnyState", 
    "RewardState", 
    "RewardStyleState", 
    "State", 
    "StateEvent", 
    "StateFlags", 
    "StateMachineEventID", 
    "VideoState", 
    "absolute_import", 
    "asBPVideoName", 
    "dependency", 
    "g_eventBus", 
    "get3DStyleProgressToken", 
    "getStyleForChapter", 
    "getStyleInfoForChapter", 
    "isProgressionComplete", 
    "lockNotificationManager", 
    "makeChapterMediaName", 
    "makeProgressionStyleMediaName", 
    "packToken", 
    "partial", 
    "processRewardsToChoose", 
    "showBPFullscreenVideo", 
    "showBattlePass", 
    "showBattlePassAwardsWindow", 
    "showBattlePassRewardsSelectionWindow", 
    "typing", 
    "viewitems"
  ]
}

### gui.battle_pass.state_machine.states.BattlePassRewardReason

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

### gui.battle_pass.state_machine.states.BattlePassRewardStateID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CHOICE", 
    "CHOICE_ITEM", 
    "CHOICE_PREVIEW", 
    "CHOICE_STYLE", 
    "LOBBY", 
    "LOBBY_FINAL", 
    "LOBBY_START", 
    "LOBBY_WAIT", 
    "REWARD", 
    "REWARD_ANY", 
    "REWARD_STYLE", 
    "VIDEO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.battle_pass.state_machine.states.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.states.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.ChoiceItemState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.ChoiceItemState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.ChoiceItemState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.ChoiceState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "choiceItem", 
    "configure"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.ChoiceState.choiceItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.ChoiceState"
}

### gui.battle_pass.state_machine.states.ChoiceState.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.ChoiceState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.ConditionTransition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ConditionTransition__condition", 
    "_ConditionTransition__invert", 
    "_Node__counter", 
    "clear", 
    "execute"
  ], 
  "bases": [
    "frameworks_common.state_machine.transitions.BaseTransition"
  ]
}

### gui.battle_pass.state_machine.states.ConditionTransition.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.ConditionTransition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.ConditionTransition.execute

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.ConditionTransition", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/transitions.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.states.IBattlePassController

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

### gui.battle_pass.state_machine.states.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IBattlePassController", 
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

### gui.battle_pass.state_machine.states.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.states.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.IGuiLoader"
}

### gui.battle_pass.state_machine.states.INotificationWindowController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.battle_pass.state_machine.states.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

### gui.battle_pass.state_machine.states.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "window"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController"
}

### gui.battle_pass.state_machine.states.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fireReleased"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.INotificationWindowController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.LobbySimpleEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BATTLE_RESULTS_POSTED", 
    "BATTLE_RESULTS_PROCESSED", 
    "BATTLE_RESULTS_SHOW_QUEST", 
    "CHANGE_SOUND_ENVIRONMENT", 
    "CLOSE_HELPLAYOUT", 
    "EVENTS_UPDATED", 
    "HIDE_HANGAR", 
    "NOTIFY_CURSOR_DRAGGING", 
    "NOTIFY_CURSOR_OVER_3DSCENE", 
    "NOTIFY_SPACE_MOVED", 
    "PREMIUM_BOUGHT", 
    "PREMIUM_XP_BONUS_CHANGED", 
    "SHOW_HELPLAYOUT", 
    "UPDATE_TANK_PARAMS", 
    "VEHICLE_PREVIEW_HIDDEN", 
    "WAITING_HIDDEN", 
    "WAITING_SHOWN"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.battle_pass.state_machine.states.LobbyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyState__battlePass", 
    "_LobbyState__notificationManager", 
    "_Node__counter", 
    "_onEntered", 
    "_onExited", 
    "configure", 
    "lobbyFinal", 
    "lobbyStart", 
    "lobbyWait"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.LobbyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.LobbyState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.LobbyState.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.LobbyState.lobbyFinal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

### gui.battle_pass.state_machine.states.LobbyState.lobbyStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

### gui.battle_pass.state_machine.states.LobbyState.lobbyWait

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.LobbyState"
}

### gui.battle_pass.state_machine.states.PreviewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PreviewState__onHidePreview", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.PreviewState._PreviewState__onHidePreview

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.PreviewState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.PreviewState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.PreviewState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.PreviewState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.PreviewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.RewardAnyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Node__counter", 
    "_RewardAnyState__battlePass", 
    "_RewardAnyState__guiLoader", 
    "_RewardAnyState__needShowBuy", 
    "_RewardAnyState__onAwardClose", 
    "_RewardAnyState__onAwardExit", 
    "_RewardAnyState__onShowBuy", 
    "_onEntered", 
    "_onExited"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardClose

- Kind: method
- Signature: (self, chapterID, newLevel, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "newLevel", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardExit

- Kind: method
- Signature: (self, chapterID, newLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "newLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onShowBuy

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.RewardAnyState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.RewardAnyState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.RewardAnyState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.RewardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_Node__counter", 
    "configure", 
    "rewardAny", 
    "rewardStyle"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.RewardState.configure

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.RewardState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.RewardState.rewardAny

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.RewardState"
}

### gui.battle_pass.state_machine.states.RewardState.rewardStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.states.RewardState"
}

### gui.battle_pass.state_machine.states.RewardStyleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "_RewardStyleState__battlePass", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.RewardStyleState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.RewardStyleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_Node__counter", 
    "_State__descendantsCache", 
    "_State__flags", 
    "_State__isEntered", 
    "_State__stateID", 
    "_onEntered", 
    "_onExited", 
    "addChild", 
    "addChildState", 
    "addTransition", 
    "clear", 
    "configure", 
    "enter", 
    "exit", 
    "getChildrenStates", 
    "getEnteredChildrenStates", 
    "getFlags", 
    "getHistoryStates", 
    "getInitial", 
    "getMachine", 
    "getRecursiveChildrenStates", 
    "getStateID", 
    "getTransitions", 
    "isAtomic", 
    "isCompound", 
    "isEntered", 
    "isFinal", 
    "isHistory", 
    "isInitial", 
    "isMachine", 
    "isParallel", 
    "isSingular", 
    "removeChild", 
    "removeChildState", 
    "removeTransition"
  ], 
  "bases": [
    "frameworks_common.state_machine.node.Node"
  ]
}

### gui.battle_pass.state_machine.states.State._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.addChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.addChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.addTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "transition", 
      "target"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.configure

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_pass.state_machine.states.State.enter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.exit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getEnteredChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getHistoryStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getRecursiveChildrenStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.getTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isAtomic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isFinal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isInitial

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isMachine

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isParallel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.isSingular

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.removeChild

- Kind: method
- Signature: (self, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.removeChildState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.State.removeTransition

- Kind: method
- Signature: (self, transition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.State", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transition"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/frameworks_common/state_machine/states.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.states.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.StateEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.StateFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.states.StateMachineEventID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CLOSE_PREVIEW", 
    "OPEN_PREVIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.states.VideoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Node__counter", 
    "_VideoState__battlePass", 
    "_onEntered"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.battle_pass.state_machine.states.VideoState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.states.VideoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/states.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.asBPVideoName

- Kind: function
- Signature: (filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filename"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.get3DStyleProgressToken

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

### gui.battle_pass.state_machine.states.getStyleForChapter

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

### gui.battle_pass.state_machine.states.getStyleInfoForChapter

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

### gui.battle_pass.state_machine.states.isProgressionComplete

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

### gui.battle_pass.state_machine.states.lockNotificationManager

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

### gui.battle_pass.state_machine.states.makeChapterMediaName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "chapterID", 
      "part"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.makeProgressionStyleMediaName

- Kind: function
- Signature: (chapterID, styleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "chapterID", 
      "styleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.packToken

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
    "filename": "scripts/client/gui/battle_pass/state_machine/state_machine_helpers.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.states.processRewardsToChoose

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

### gui.battle_pass.state_machine.states.showBPFullscreenVideo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "videoName", 
      "audioName", 
      "onVideoClosed"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_helpers.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.showBattlePass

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

### gui.battle_pass.state_machine.states.showBattlePassAwardsWindow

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

### gui.battle_pass.state_machine.states.showBattlePassRewardsSelectionWindow

- Kind: function
- Signature: (chapterID=0, level=0, onRewardsReceivedCallback=, onCloseCallback=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "chapterID", 
      "level", 
      "onRewardsReceivedCallback", 
      "onCloseCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 2074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.states.viewitems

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

- gui.battle_pass.state_machine.states.BattlePassRewardReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.BattlePassRewardStateID — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_pass.state_machine.states.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.state_machine.states.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.state_machine.states.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.state_machine.states.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.state_machine.states.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.state_machine.states.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER — DECLARES_METHOD → gui.battle_pass.state_machine.states.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.battle_pass.state_machine.states.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ChoiceItemState — DECLARES_METHOD → gui.battle_pass.state_machine.states.ChoiceItemState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.ChoiceItemState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ChoiceState — DECLARES_METHOD → gui.battle_pass.state_machine.states.ChoiceState.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.ChoiceState — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.ChoiceState.choiceItem (Runtime property descriptor)
- gui.battle_pass.state_machine.states.ChoiceState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.ConditionTransition — DECLARES_METHOD → gui.battle_pass.state_machine.states.ConditionTransition.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.states.ConditionTransition — DECLARES_METHOD → gui.battle_pass.state_machine.states.ConditionTransition.execute (Runtime class dictionary)
- gui.battle_pass.state_machine.states.ConditionTransition — INHERITS → frameworks_common.state_machine.transitions.BaseTransition (Runtime class __bases__)
- gui.battle_pass.state_machine.states.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.states.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_METHOD → gui.battle_pass.state_machine.states.IGuiLoader.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_METHOD → gui.battle_pass.state_machine.states.IGuiLoader.init (Runtime class dictionary)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.formatters (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.scale (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.tutorial (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.battle_pass.state_machine.states.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.append (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.hasLock (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.hasWindow (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.isExecuting (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.lock (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.postponeActive (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.releasePostponed (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_METHOD → gui.battle_pass.state_machine.states.INotificationWindowController.unlock (Runtime class dictionary)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- gui.battle_pass.state_machine.states.INotificationWindowController — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.INotificationWindowController.postponedCount (Runtime property descriptor)
- gui.battle_pass.state_machine.states.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.states.LobbySimpleEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.battle_pass.state_machine.states.LobbyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.LobbyState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.LobbyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.LobbyState._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.LobbyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.LobbyState.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.LobbyState — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.LobbyState.lobbyFinal (Runtime property descriptor)
- gui.battle_pass.state_machine.states.LobbyState — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.LobbyState.lobbyStart (Runtime property descriptor)
- gui.battle_pass.state_machine.states.LobbyState — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.LobbyState.lobbyWait (Runtime property descriptor)
- gui.battle_pass.state_machine.states.LobbyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.PreviewState — DECLARES_METHOD → gui.battle_pass.state_machine.states.PreviewState._PreviewState__onHidePreview (Runtime class dictionary)
- gui.battle_pass.state_machine.states.PreviewState — DECLARES_METHOD → gui.battle_pass.state_machine.states.PreviewState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.PreviewState — DECLARES_METHOD → gui.battle_pass.state_machine.states.PreviewState._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.PreviewState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardAnyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardClose (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onAwardExit (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.RewardAnyState._RewardAnyState__onShowBuy (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.RewardAnyState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState — DECLARES_METHOD → gui.battle_pass.state_machine.states.RewardAnyState._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardAnyState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardState — DECLARES_METHOD → gui.battle_pass.state_machine.states.RewardState.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardState — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.RewardState.rewardAny (Runtime property descriptor)
- gui.battle_pass.state_machine.states.RewardState — DECLARES_PROPERTY → gui.battle_pass.state_machine.states.RewardState.rewardStyle (Runtime property descriptor)
- gui.battle_pass.state_machine.states.RewardState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.RewardStyleState — DECLARES_METHOD → gui.battle_pass.state_machine.states.RewardStyleState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.RewardStyleState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.StateEvent — DECLARES_METHOD → gui.battle_pass.state_machine.states.StateEvent.getArgument (Runtime class dictionary)
- gui.battle_pass.state_machine.states.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.StateMachineEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State._onExited (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.addChild (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.addChildState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.addTransition (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.clear (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.configure (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.enter (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.exit (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getChildrenStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getEnteredChildrenStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getFlags (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getHistoryStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getInitial (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getMachine (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getRecursiveChildrenStates (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getStateID (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.getTransitions (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isAtomic (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isCompound (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isFinal (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isHistory (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isInitial (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isMachine (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isParallel (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.isSingular (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.removeChild (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.removeChildState (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — DECLARES_METHOD → gui.battle_pass.state_machine.states.State.removeTransition (Runtime class dictionary)
- gui.battle_pass.state_machine.states.State — INHERITS → frameworks_common.state_machine.node.Node (Runtime class __bases__)
- gui.battle_pass.state_machine.states.VideoState — DECLARES_METHOD → gui.battle_pass.state_machine.states.VideoState._onEntered (Runtime class dictionary)
- gui.battle_pass.state_machine.states.VideoState — INHERITS → frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.battle_pass.state_machine.states.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.states — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.state_machine.states — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:02Z | runtime_introspection | Read-only REPL inventory: 221 symbols and 207 relationships.
