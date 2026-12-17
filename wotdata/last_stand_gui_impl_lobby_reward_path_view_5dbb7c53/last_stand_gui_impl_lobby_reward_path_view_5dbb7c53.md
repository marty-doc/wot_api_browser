# last_stand.gui.impl.lobby.reward_path_view runtime API

- Module: last_stand.gui.impl.lobby.reward_path_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:50Z
- Symbols: 192
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.reward_path_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AdditionalDataTooltipView", 
    "BackportTooltipWindow", 
    "BoosterTooltipView", 
    "BundleCard", 
    "IDifficultyLevelController", 
    "ILSArtefactsController", 
    "ILSController", 
    "PointsTooltipView", 
    "QuestsCardPresenter", 
    "R", 
    "REWARD_PATH_ENTER", 
    "REWARD_PATH_EXIT", 
    "RewardPathArtefactViewModel", 
    "RewardPathView", 
    "RewardPathViewModel", 
    "RewardPathWindow", 
    "SequenceIDGenerator", 
    "SwitcherPresenter", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "_R_BACKPORT_TOOLTIP", 
    "absolute_import", 
    "createTooltipData", 
    "dependency", 
    "events", 
    "fillRewards", 
    "g_eventBus", 
    "getLobbyStateMachine", 
    "playSound", 
    "showMetaIntroView", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.AdditionalDataTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "eventsCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/booster_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView"
}

### last_stand.gui.impl.lobby.reward_path_view.BundleCard

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BundleCard__fillModel", 
    "_BundleCard__onBundlesUpdated", 
    "_BundleCard__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/bundle_card.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onBundlesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/bundle_card.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/bundle_card.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/bundle_card.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.BundleCard._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/widgets/bundle_card.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.BundleCard.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.BundleCard"
}

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCurrentQueueType", 
    "getLastSelectedLevel", 
    "getLevelInfo", 
    "getLevelsInfo", 
    "getSelectedLevel", 
    "onChangeDifficultyLevel", 
    "onChangeDifficultyLevelStatus", 
    "onLevelsInfoReady", 
    "selectLevel"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getCurrentQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLastSelectedLevel

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelInfo

- Kind: method
- Signature: (self, levelNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "levelNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.selectLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/difficulty_level_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "artefactsSorted", 
    "geArtefactIDFromOpenToken", 
    "getArtefact", 
    "getArtefactIDByIndex", 
    "getArtefactProgressPointsCost", 
    "getArtefactsCount", 
    "getAvailableArtefactProgress", 
    "getCurrentArtefactProgress", 
    "getFinalArtefact", 
    "getIndex", 
    "getKingRewardArtefact", 
    "getLackOfPointsForArtefact", 
    "getLackOfPointsForArtefacts", 
    "getLastUnopenedArtefactId", 
    "getMainGift", 
    "getMaxArtefactsProgress", 
    "getProgressPointsQuantity", 
    "getRareAttachmentsFromArtefact", 
    "isAnyArtefactsHasLootBoxGift", 
    "isArtefactHasLootBoxGift", 
    "isArtefactOpened", 
    "isArtefactReceived", 
    "isEnabled", 
    "isFinalArtefact", 
    "isKingRewardArtefact", 
    "isProgressCompleted", 
    "onArtefactSettingsUpdated", 
    "onArtefactStatusUpdated", 
    "onProgressPointsUpdated", 
    "openArtefact", 
    "regularArtefacts", 
    "remainNotOpened", 
    "resetSelectedArtefactID", 
    "selectedArtefactID"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.artefactsSorted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.geArtefactIDFromOpenToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactIDByIndex

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactProgressPointsCost

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getAvailableArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getCurrentArtefactProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getFinalArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getIndex

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getKingRewardArtefact

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLastUnopenedArtefactId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMainGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMaxArtefactsProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getProgressPointsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getRareAttachmentsFromArtefact

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isAnyArtefactsHasLootBoxGift

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactHasLootBoxGift

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactReceived

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isFinalArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isKingRewardArtefact

- Kind: method
- Signature: (self, artefect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isProgressCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.openArtefact

- Kind: method
- Signature: (self, artefactID, isSkipQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "artefactID", 
      "isSkipQuest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.regularArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.remainNotOpened

- Kind: method
- Signature: (self, artefactID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "artefactID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.resetSelectedArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_artefacts_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.selectedArtefactID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController"
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController"
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_PointsTooltipView__ctx", 
    "_PointsTooltipView__isPostBattle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "lsCtrl", 
    "lsShopCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/tooltips/points_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView"
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_QuestsCardPresenter__eventsCache", 
    "_QuestsCardPresenter__fillViewModel", 
    "_QuestsCardPresenter__getActiveQuest", 
    "_QuestsCardPresenter__getFirstBonusConditionCumulativeProgress", 
    "_QuestsCardPresenter__getFirstConditionIcon", 
    "_QuestsCardPresenter__getTimeToStatusChange", 
    "_QuestsCardPresenter__initQuest", 
    "_QuestsCardPresenter__isDailyQuest", 
    "_QuestsCardPresenter__lsCtrl", 
    "_QuestsCardPresenter__onClick", 
    "_QuestsCardPresenter__onMarkAsViewed", 
    "_QuestsCardPresenter__onNotifyStatusChange", 
    "_QuestsCardPresenter__onSyncQuestCompleted", 
    "_QuestsCardPresenter__onTokensUpdated", 
    "_QuestsCardPresenter__questsCache", 
    "_QuestsCardPresenter__setWidgetState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getFirstConditionKeyName", 
    "_init", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__fillViewModel

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest

- Kind: method
- Signature: (self, checker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checker"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon

- Kind: method
- Signature: (self, quest, questConditions, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "quest", 
      "questConditions", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__initQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__setWidgetState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getFirstConditionKeyName

- Kind: method
- Signature: (self, questConditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questConditions"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/gsw_cards/quests_card_presenter.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.REWARD_PATH_ENTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.reward_path_view.REWARD_PATH_EXIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCost", 
    "getId", 
    "getIndex", 
    "getIsCompleted", 
    "getRewards", 
    "getRewardsType", 
    "setCost", 
    "setId", 
    "setIndex", 
    "setIsCompleted", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setCost

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_artefact_view_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_MAX_BONUSES_IN_VIEW", 
    "_RewardPathView__fillArtefacts", 
    "_RewardPathView__fillItems", 
    "_RewardPathView__onArtefactStatusUpdated", 
    "_RewardPathView__onClose", 
    "_RewardPathView__onPointsUpdated", 
    "_RewardPathView__onViewLoaded", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getChildComponents", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "difficultyCtrl", 
    "lsArtefactsCtrl", 
    "lsCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillArtefacts

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onArtefactStatusUpdated

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onPointsUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onViewLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/reward_path_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathView"
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getArtefacts", 
    "getArtefactsType", 
    "getCurrentArtefactID", 
    "getOpenFromQuestCard", 
    "getPoints", 
    "goToMission", 
    "onAbout", 
    "onClose", 
    "onShowIntro", 
    "onViewLoaded", 
    "setArtefacts", 
    "setCurrentArtefactID", 
    "setOpenFromQuestCard", 
    "setPoints"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefacts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefactsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getCurrentArtefactID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getOpenFromQuestCard

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setArtefacts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setCurrentArtefactID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setOpenFromQuestCard

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/gen/view_models/views/lobby/reward_path_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.RewardPathWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator"
}

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator"
}

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onClose", 
    "_onEventDisabled", 
    "_onLoading", 
    "lsCtrl", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onEventDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/base_view.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent"
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.reward_path_view.WindowImpl"
}

### last_stand.gui.impl.lobby.reward_path_view._R_BACKPORT_TOOLTIP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.reward_path_view.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.fillRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonusRewards", 
      "bonusModels", 
      "maxBonuseInView", 
      "idGen", 
      "skipBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/ls_helpers/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.getLobbyStateMachine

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
    "filename": "scripts/client/gui/Scaleform/lobby_entry.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.playSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/sounds/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.reward_path_view.showMetaIntroView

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.reward_path_view.AdditionalDataTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.BoosterTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__fillModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onBundlesUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.BundleCard._BundleCard__onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.BundleCard._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.BundleCard._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.BundleCard.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.BundleCard — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getCurrentQueueType (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLastSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getLevelsInfo (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.getSelectedLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController.selectLevel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.IDifficultyLevelController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.artefactsSorted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.geArtefactIDFromOpenToken (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactIDByIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactProgressPointsCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getArtefactsCount (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getAvailableArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getCurrentArtefactProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLackOfPointsForArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getLastUnopenedArtefactId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMainGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getMaxArtefactsProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getProgressPointsQuantity (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.getRareAttachmentsFromArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isAnyArtefactsHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactHasLootBoxGift (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isArtefactReceived (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isFinalArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isKingRewardArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.isProgressCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.openArtefact (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.regularArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.remainNotOpened (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.resetSelectedArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController.selectedArtefactID (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ILSArtefactsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.PointsTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__fillViewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getActiveQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstBonusConditionCumulativeProgress (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getFirstConditionIcon (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__getTimeToStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__initQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__isDailyQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onMarkAsViewed (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onNotifyStatusChange (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onSyncQuestCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__onTokensUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._QuestsCardPresenter__setWidgetState (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._getFirstConditionKeyName (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._init (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.QuestsCardPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.getRewardsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setCost (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIndex (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setIsCompleted (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel.setRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathArtefactViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getArtefactsType (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getCurrentArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getOpenFromQuestCard (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.getPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setCurrentArtefactID (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setOpenFromQuestCard (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel.setPoints (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillArtefacts (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__fillItems (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onArtefactStatusUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onPointsUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._RewardPathView__onViewLoaded (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.RewardPathView.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.RewardPathView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathView — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.RewardPathWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.max (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.next (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onClose (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onEventDisabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter.onPrbEntitySwitched (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.SwitcherPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._constructChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getChildComponents (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._getRoot (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._initChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._prepareChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._registerChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._removeChildren (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._setChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent._unregisterChild (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent.prepare (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.ViewComponent.setEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependencies (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.ViewComponent.dependents (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onClosed (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.WindowImpl._onMinimize (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.WindowImpl.cascade (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.WindowImpl.center (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.reward_path_view.WindowImpl.move (Runtime class dictionary)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.WindowImpl.area (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — DECLARES_PROPERTY → last_stand.gui.impl.lobby.reward_path_view.WindowImpl.windowModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.reward_path_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- last_stand.gui.impl.lobby.reward_path_view — IMPORTS → gui.shared.events (Runtime module namespace reference)
- last_stand.gui.impl.lobby.reward_path_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.reward_path_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:50Z | runtime_introspection | Read-only REPL inventory: 192 symbols and 188 relationships.
