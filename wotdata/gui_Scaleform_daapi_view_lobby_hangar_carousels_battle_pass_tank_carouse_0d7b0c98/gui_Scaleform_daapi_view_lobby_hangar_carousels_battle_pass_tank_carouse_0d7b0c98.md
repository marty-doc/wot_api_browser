# gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel runtime API

- Module: gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:35Z
- Symbols: 143
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattlePassCarouselDataProvider", 
    "BattlePassCarouselFilter", 
    "BattlePassTankCarousel", 
    "IBattlePassController", 
    "TankCarousel", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_buildVehicle", 
    "_isBattlePassHidden", 
    "battlePassController"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider._buildVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/carousel_data_provider.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider._isBattlePassHidden

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/carousel_data_provider.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_BattlePassCarouselFilter__battlePassController", 
    "load", 
    "save"
  ], 
  "bases": [
    "gui.filters.carousel_filter.CarouselFilter"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/filters/battle_pass_carousel_filter.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattlePassTankCarousel__onBattlePassSettingsChanged", 
    "_BattlePassTankCarousel__onPointsUpdated", 
    "_BattlePassTankCarousel__onViewLoaded", 
    "_battlePassController", 
    "_dispose", 
    "_getFiltersPopoverAlias", 
    "_populate", 
    "_updateFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._updateFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/battle_pass/tank_carousel.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController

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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController", 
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

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_TankCarousel__onFittingUpdate", 
    "_TankCarousel__onInventoryUpdate", 
    "_TankCarousel__onServerSettingChanged", 
    "_TankCarousel__onViewLoaded", 
    "_dispose", 
    "_getFilters", 
    "_getFiltersPopoverAlias", 
    "_getFiltersVisible", 
    "_getInitialFilterVO", 
    "_onCarouselSettingsChange", 
    "_onServerSettingChanged", 
    "_populate", 
    "_updateDynamicFilters", 
    "buyRentPromotion", 
    "buySlot", 
    "buyTank", 
    "getCarouselAlias", 
    "hasCustomization", 
    "hasRoles", 
    "itemsCache", 
    "lobbyContext", 
    "restoreCtrl", 
    "restoreTank", 
    "selectTelecomRentalVehicle", 
    "setFilter", 
    "setRowCount", 
    "updateAvailability", 
    "updateParams", 
    "updateVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onFittingUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onInventoryUpdate

- Kind: method
- Signature: (self, invDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onViewLoaded

- Kind: method
- Signature: (self, view, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "view"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getFiltersPopoverAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getFiltersVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getInitialFilterVO

- Kind: method
- Signature: (self, contexts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contexts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._onCarouselSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._onServerSettingChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "skipVehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._updateDynamicFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.buyRentPromotion

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.buySlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.buyTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.getCarouselAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.hasCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.hasRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.restoreTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.selectTelecomRentalVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.setFilter

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.setRowCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.updateAvailability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.updateParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.updateVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicles", 
      "filterCriteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/carousels/basic/tank_carousel.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider._isBattlePassHidden (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselDataProvider — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.carousel_data_provider.HangarCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassCarouselFilter — INHERITS → gui.filters.carousel_filter.CarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onPointsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._BattlePassTankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel._updateFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.BattlePassTankCarousel — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.carousels.basic.tank_carousel.TankCarousel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onFittingUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._TankCarousel__onViewLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getFiltersPopoverAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getFiltersVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._getInitialFilterVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._onCarouselSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel._updateDynamicFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.buyRentPromotion (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.buySlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.buyTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.getCarouselAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.hasCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.hasRoles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.restoreTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.selectTelecomRentalVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.setRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.updateAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.updateParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel.updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.TankCarousel — INHERITS → gui.Scaleform.daapi.view.meta.TankCarouselMeta.TankCarouselMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.carousels.battle_pass.tank_carousel — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:35Z | runtime_introspection | Read-only REPL inventory: 143 symbols and 143 relationships.
