# gui.battle_pass.state_machine.delegator runtime API

- Module: gui.battle_pass.state_machine.delegator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:00Z
- Symbols: 134
- Resources: 0

## Runtime symbols

### gui.battle_pass.state_machine.delegator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BPReason", 
    "BattlePassRewardLogic", 
    "IBattlePassController", 
    "IItemsCache", 
    "StateEvent", 
    "StateMachineEventID", 
    "StringEvent", 
    "absolute_import", 
    "dependency", 
    "separateRewards", 
    "typing"
  ]
}

### gui.battle_pass.state_machine.delegator.BPReason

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

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_BattlePassRewardLogic__battlePassController", 
    "_BattlePassRewardLogic__getChapterFromRewardsToChoose", 
    "_BattlePassRewardLogic__getValidRewardsToChoose", 
    "_BattlePassRewardLogic__itemsCache", 
    "_BattlePassRewardLogic__machine", 
    "_BattlePassRewardLogic__startAfterTurningOnMachine", 
    "extendRewards", 
    "getChosenStyleChapter", 
    "getLeftRewardsCount", 
    "getRewardsToChoose", 
    "hasActiveFlow", 
    "hasRewardToChoose", 
    "postClosePreview", 
    "postPreviewOpen", 
    "postStateEvent", 
    "postStringEvent", 
    "setChapterForStyle", 
    "start", 
    "startManualFlow", 
    "startRewardFlow", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose

- Kind: method
- Signature: (rewardsToChoose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardsToChoose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose

- Kind: method
- Signature: (self, rewardsToChoose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewardsToChoose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.extendRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getChosenStyleChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getLeftRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getRewardsToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasActiveFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasRewardToChoose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postClosePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postPreviewOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStateEvent

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStringEvent

- Kind: method
- Signature: (self, eventID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.setChapterForStyle

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startManualFlow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "rewardsToChoose", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startRewardFlow

- Kind: method
- Signature: (self, rewards, data, packageRewards, starterPack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rewards", 
      "data", 
      "packageRewards", 
      "starterPack"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.BattlePassRewardLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/delegator.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.state_machine.delegator.IBattlePassController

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

### gui.battle_pass.state_machine.delegator.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IBattlePassController", 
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

### gui.battle_pass.state_machine.delegator.IItemsCache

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

### gui.battle_pass.state_machine.delegator.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache", 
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

### gui.battle_pass.state_machine.delegator.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache", 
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

### gui.battle_pass.state_machine.delegator.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache", 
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

### gui.battle_pass.state_machine.delegator.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache", 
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

### gui.battle_pass.state_machine.delegator.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.IItemsCache"
}

### gui.battle_pass.state_machine.delegator.StateEvent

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

### gui.battle_pass.state_machine.delegator.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.state_machine.delegator.StateEvent", 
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

### gui.battle_pass.state_machine.delegator.StateMachineEventID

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

### gui.battle_pass.state_machine.delegator.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.battle_pass.state_machine.delegator.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_pass.state_machine.delegator.StringEvent"
}

### gui.battle_pass.state_machine.delegator.separateRewards

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/state_machine/state_machine_helpers.py", 
    "first_line": 38, 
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

- gui.battle_pass.state_machine.delegator.BPReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getChapterFromRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic._BattlePassRewardLogic__getValidRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.extendRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getChosenStyleChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getLeftRewardsCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.getRewardsToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasActiveFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.hasRewardToChoose (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postClosePreview (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postPreviewOpen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStateEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.postStringEvent (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.setChapterForStyle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.start (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startManualFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.startRewardFlow (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.BattlePassRewardLogic.stop (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.BattlePassRewardLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.fini (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.init (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.IItemsCache.update (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.IItemsCache.items (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StateEvent — DECLARES_METHOD → gui.battle_pass.state_machine.delegator.StateEvent.getArgument (Runtime class dictionary)
- gui.battle_pass.state_machine.delegator.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StateMachineEventID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator.StringEvent — DECLARES_PROPERTY → gui.battle_pass.state_machine.delegator.StringEvent.token (Runtime property descriptor)
- gui.battle_pass.state_machine.delegator.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.battle_pass.state_machine.delegator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_pass.state_machine.delegator — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:00Z | runtime_introspection | Read-only REPL inventory: 134 symbols and 134 relationships.
