# grinch_progression.gui.shared.event_dispatcher runtime API

- Module: grinch_progression.gui.shared.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:19Z
- Symbols: 69
- Resources: 0

## Runtime symbols

### grinch_progression.gui.shared.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IGrinchProgressionController", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "R", 
    "SystemMessages", 
    "UseFading", 
    "WindowNotificationCommand", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_prbLoader", 
    "isHangarLoaded", 
    "isViewLoaded", 
    "showAboutGameBoard", 
    "showAttachmentRewardWindow", 
    "showGameBoardProgressionInfoView", 
    "showGameBoardView", 
    "showGrinchResultsView", 
    "showHangar", 
    "showIntoVideoWindow"
  ]
}

### grinch_progression.gui.shared.event_dispatcher.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.enoughForClaimReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getChapterDates

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getClaimableRewardsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentSeasonChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getEndEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getFinalStepPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getGrinchVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getIsFirstEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getMaxChapterStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPointsSeenCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPreviousPointsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getProgressionState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getStartEventDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getTimeTillSeasonStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getUserProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isStepClaimed

- Kind: method
- Signature: (self, chapterId, stepId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterId", 
      "stepId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setClaimableRewardsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setIsFirstEntry

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPointsSeenCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPreviousPointsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/skeletons/game_controller.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader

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

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader", 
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

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader", 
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

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController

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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.append

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Kind: method
- Signature: (self, window)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.lock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController", 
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

### grinch_progression.gui.shared.event_dispatcher.UseFading

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/notification_commands.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.isHangarLoaded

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
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.isViewLoaded

- Kind: function
- Signature: (layoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "layoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.showAboutGameBoard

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
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.showAttachmentRewardWindow

- Kind: function
- Signature: (element, isFirstEntry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "element", 
      "isFirstEntry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.showGameBoardProgressionInfoView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.shared.event_dispatcher.showGameBoardView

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
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.showGrinchResultsView

- Kind: function
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.showHangar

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
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.event_dispatcher.showIntoVideoWindow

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
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 61, 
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

- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — DECLARES_PROPERTY → grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.UseFading — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand — DECLARES_METHOD → grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand — INHERITS → gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- grinch_progression.gui.shared.event_dispatcher — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- grinch_progression.gui.shared.event_dispatcher — IMPORTS → gui.shared.events (Runtime module namespace reference)
- grinch_progression.gui.shared.event_dispatcher — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:19Z | runtime_introspection | Read-only REPL inventory: 69 symbols and 62 relationships.
