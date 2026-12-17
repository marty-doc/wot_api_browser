# gui.game_loading.state_machine.states.player_loading runtime API

- Module: gui.game_loading.state_machine.states.player_loading
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:21Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.game_loading.state_machine.states.player_loading

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseGroupTickingStates", 
    "GameLoadingPreferences", 
    "GameLoadingStates", 
    "ImageViewSettingsModel", 
    "MINIMUM_PLAYER_LOADING_PROGRESS_BAR_MAX_VALUE", 
    "MilestoneProgressBarStateComponent", 
    "MilestoneStatusTextStateComponent", 
    "PlayerLoadingMilestoneProgressStateComponent", 
    "PlayerLoadingSlideState", 
    "PlayerLoadingState", 
    "PlayerLoadingStatusTextStateComponent", 
    "SlideState", 
    "StateFlags", 
    "TickingMode", 
    "game_loading_bindings", 
    "typing"
  ]
}

### gui.game_loading.state_machine.states.player_loading.BaseGroupTickingStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "manualTick"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

### gui.game_loading.state_machine.states.player_loading.BaseGroupTickingStates.manualTick

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.BaseGroupTickingStates", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepNumber"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/base.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_gameLoadingPrefs", 
    "getLoadingMax", 
    "setLoadingMax"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences.getLoadingMax

- Kind: method
- Signature: (self, slideID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slideID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/preferences.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences.setLoadingMax

- Kind: method
- Signature: (self, slideID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slideID", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/preferences.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.GameLoadingStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CLIENT_INIT", 
    "CLIENT_INIT_LOADING", 
    "CLIENT_INIT_LOADING_PROGRESS", 
    "CLIENT_INIT_LOADING_SLIDE", 
    "CLIENT_INIT_LOADING_STATUS", 
    "CLIENT_INIT_LOADING_STUB", 
    "CLIENT_INIT_LOGOS", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "PLAYER_LOADING", 
    "PLAYER_LOADING_PROGRESS", 
    "PLAYER_LOADING_SLIDE", 
    "PLAYER_LOADING_STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.game_loading.state_machine.states.player_loading.ImageViewSettingsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.player_loading.MINIMUM_PLAYER_LOADING_PROGRESS_BAR_MAX_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getMilestoneLimit", 
    "_isLimitReached", 
    "_milestone", 
    "_milestoneLimit", 
    "_milestonesHandler", 
    "_onMilestoneReached", 
    "_onMilestoneTypeChanged", 
    "_retainMilestones", 
    "_start", 
    "_stop", 
    "setRetainMilestones"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent"
  ]
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._getMilestoneLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._isLimitReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._onMilestoneReached

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMilestone"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._onMilestoneTypeChanged

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMilestone"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent.setRetainMilestones

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/progress_bar.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_milestone", 
    "_milestonesHandler", 
    "_onMilestoneReached", 
    "_onMilestoneTypeChanged", 
    "_retainMilestones", 
    "_setStatus", 
    "_start", 
    "_stop", 
    "_task", 
    "setRetainMilestones"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseTickingState"
  ]
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._onMilestoneReached

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMilestone"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/status_text.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._onMilestoneTypeChanged

- Kind: method
- Signature: (self, newMilestone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newMilestone"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/status_text.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._setStatus

- Kind: method
- Signature: (newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "newStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/status_text.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/status_text.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/status_text.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._task

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/status_text.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent.setRetainMilestones

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/components/status_text.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingMilestoneProgressStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_Node__counter", 
    "_saveProgressMax"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent"
  ]
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingMilestoneProgressStateComponent._saveProgressMax

- Kind: method
- Signature: (self, progressMax)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.PlayerLoadingMilestoneProgressStateComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressMax"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/player_loading.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingSlideState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.SlideState"
  ]
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Node__counter", 
    "_onEntered", 
    "configure", 
    "mainState", 
    "progressState", 
    "setRetainMilestones", 
    "statusTextState"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseGroupTickingStates"
  ]
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.PlayerLoadingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/player_loading.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.configure

- Kind: method
- Signature: (self, preferences, images, progressSetting, milestonesSettings, viewSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.PlayerLoadingState", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "preferences", 
      "images", 
      "progressSetting", 
      "milestonesSettings", 
      "viewSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/player_loading.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.mainState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.player_loading.PlayerLoadingState"
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.progressState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.player_loading.PlayerLoadingState"
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.setRetainMilestones

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.PlayerLoadingState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/player_loading.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.statusTextState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.player_loading.PlayerLoadingState"
}

### gui.game_loading.state_machine.states.player_loading.PlayerLoadingStatusTextStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_Node__counter"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent"
  ]
}

### gui.game_loading.state_machine.states.player_loading.SlideState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_beforeView", 
    "_firstImageToShow", 
    "_firstShownImage", 
    "_imageViewSettings", 
    "_lastShownImage", 
    "_onMinDurationTimeReached", 
    "_selectResource", 
    "_startFromFirstShownImage", 
    "_stop", 
    "_view", 
    "lastShownImage", 
    "setImage"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState"
  ]
}

### gui.game_loading.state_machine.states.player_loading.SlideState._beforeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.SlideState._onMinDurationTimeReached

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.SlideState._selectResource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.SlideState._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.SlideState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.SlideState._view

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.SlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.SlideState.lastShownImage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.player_loading.SlideState"
}

### gui.game_loading.state_machine.states.player_loading.SlideState.setImage

- Kind: method
- Signature: (self, image)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.state_machine.states.player_loading.SlideState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "image"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/state_machine/states/slide.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.state_machine.states.player_loading.StateFlags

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

### gui.game_loading.state_machine.states.player_loading.TickingMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTH", 
    "MANUAL", 
    "SELF_TICKING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.state_machine.states.player_loading.BaseGroupTickingStates — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.BaseGroupTickingStates.manualTick (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.BaseGroupTickingStates — INHERITS → gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences.getLoadingMax (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences.setLoadingMax (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.GameLoadingPreferences — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.GameLoadingStates — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.GameLoadingStates — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.ImageViewSettingsModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._getMilestoneLimit (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._isLimitReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._onMilestoneReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._onMilestoneTypeChanged (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneProgressBarStateComponent — INHERITS → gui.game_loading.state_machine.states.components.progress_bar.ProgressBarStateComponent (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._onMilestoneReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._onMilestoneTypeChanged (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._setStatus (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._start (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent._task (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.MilestoneStatusTextStateComponent — INHERITS → gui.game_loading.state_machine.states.base.BaseTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingMilestoneProgressStateComponent — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.PlayerLoadingMilestoneProgressStateComponent._saveProgressMax (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingMilestoneProgressStateComponent — INHERITS → gui.game_loading.state_machine.states.components.progress_bar.MilestoneProgressBarStateComponent (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingSlideState — INHERITS → gui.game_loading.state_machine.states.slide.SlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.PlayerLoadingState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.configure (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.setRetainMilestones (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.mainState (Runtime property descriptor)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.progressState (Runtime property descriptor)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.player_loading.PlayerLoadingState.statusTextState (Runtime property descriptor)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingState — INHERITS → gui.game_loading.state_machine.states.base.BaseGroupTickingStates (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.PlayerLoadingStatusTextStateComponent — INHERITS → gui.game_loading.state_machine.states.components.status_text.MilestoneStatusTextStateComponent (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.SlideState._beforeView (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.SlideState._onMinDurationTimeReached (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.SlideState._selectResource (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.SlideState._stop (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.SlideState._view (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.SlideState — DECLARES_METHOD → gui.game_loading.state_machine.states.player_loading.SlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.player_loading.SlideState — DECLARES_PROPERTY → gui.game_loading.state_machine.states.player_loading.SlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.player_loading.SlideState — INHERITS → gui.game_loading.state_machine.states.base.BaseViewResourcesTickingState (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.StateFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading.TickingMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.states.player_loading — IMPORTS → game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.player_loading — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:21Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 47 relationships.
